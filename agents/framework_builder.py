"""
论文框架构建代理
基于智能学术专家方法论的第三步：搭建论文逻辑框架
"""

from typing import Dict, Any
import asyncio
import os
from crewai import Agent, Task, Crew, LLM

from models.paper import ThemeAnalysis, PaperFramework

class FrameworkBuilderAgent:
    """论文框架构建代理类"""

    def __init__(self, model_name: str = "gemini/gemini-2.0-flash"):
        """初始化代理"""
        # 使用CrewAI原生Gemini支持
        self.llm = LLM(
            model=model_name,
            api_key=os.getenv("GOOGLE_API_KEY")
        )

        self.agent = Agent(
            role="论文结构设计专家",
            goal="基于研究问题构建逻辑严谨的论文框架",
            backstory="""您是一位论文写作专家，擅长设计学术论文的逻辑结构。
            您的任务是根据研究问题，构建符合学术规范的论文框架，
            确保各章节之间逻辑连贯，论证充分。""",
            llm=self.llm,
            verbose=True
        )

    async def execute(self, theme_analysis: ThemeAnalysis) -> PaperFramework:
        """执行框架构建"""
        try:
            prompt = self._build_framework_prompt(theme_analysis)

            task = Task(
                description=prompt,
                agent=self.agent,
                expected_output="""请返回JSON格式的论文框架：
                {
                    "research_question": "研究问题",
                    "outline": {"章节名": "章节描述"},
                    "section_requirements": {"章节名": ["要求1", "要求2"]},
                    "literature_references": {"章节名": [1, 2, 3]}
                }"""
            )

            crew = Crew(agents=[self.agent], tasks=[task], verbose=True)
            result = await asyncio.get_event_loop().run_in_executor(None, crew.kickoff)

            return self._parse_framework_result(str(result), theme_analysis)

        except Exception as e:
            print(f"框架构建失败: {str(e)}")
            return PaperFramework(
                research_question=theme_analysis.proposed_research_question,
                outline={"引言": "框架构建失败", "方法": "框架构建失败", "结果": "框架构建失败", "讨论": "框架构建失败"},
                section_requirements={},
                literature_references={}
            )

    def _build_framework_prompt(self, theme_analysis: ThemeAnalysis) -> str:
        """构建框架构建提示词"""
        prompt = f"""我们的研究问题是：{theme_analysis.proposed_research_question}

基于此问题，以及前述文献的观点，为一篇标准的学术论文生成一份详细提纲。

要求采用经典的IMRaD结构（引言-方法-结果-讨论）或其他适合的学术结构。

对于每个主要章节，请指明：
1. 该部分需要论证的核心子观点是什么？
2. 需要引用哪些文献来支持这个子观点？

请确保提纲逻辑层层递进，最终能有力地回答研究问题。

共同主题：{', '.join(theme_analysis.common_themes)}
研究空白：{', '.join(theme_analysis.research_gaps)}"""

        return prompt

    def _parse_framework_result(self, result: str, theme_analysis: ThemeAnalysis) -> PaperFramework:
        """解析框架结果"""
        try:
            import json
            import re

            json_match = re.search(r'\{.*\}', result, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                return PaperFramework(**data)
            else:
                return self._manual_parse_framework(result, theme_analysis)
        except:
            return self._manual_parse_framework(result, theme_analysis)

    def _manual_parse_framework(self, result: str, theme_analysis: ThemeAnalysis) -> PaperFramework:
        """手动解析框架"""
        return PaperFramework(
            research_question=theme_analysis.proposed_research_question,
            outline={"引言": "介绍研究背景", "文献综述": "综述相关工作", "方法": "描述研究方法", "结果": "呈现研究结果", "讨论": "讨论意义和局限性", "结论": "总结贡献"},
            section_requirements={
                "引言": ["阐述研究背景", "提出研究问题", "说明研究意义"],
                "文献综述": ["综述相关工作", "识别研究空白"],
                "方法": ["详细描述方法", "说明数据收集"],
                "结果": ["呈现发现", "使用图表展示"],
                "讨论": ["解释结果意义", "讨论局限性"],
                "结论": ["总结主要发现", "提出未来工作"]
            },
            literature_references={}
        )
