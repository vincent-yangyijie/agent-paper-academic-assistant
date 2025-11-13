"""
主题挖掘代理
基于智能学术专家方法论的第二步：主题挖掘与论文立意
"""

from typing import List, Dict, Any
import re
import asyncio
import os
from crewai import Agent, Task, Crew

from models.paper import LiteratureSummary, ThemeAnalysis

class GeminiLLM:
    """占位类（保留历史结构，不再直接使用）"""
    def __init__(self, model_name: str = "gemini-2.0-flash"):
        self.model_name = model_name

class ThemeMinerAgent:
    """主题挖掘代理类"""

    def __init__(self, model_name: str = "gemini-2.0-flash"):
        """初始化代理"""
        # 设置 GEMINI_API_KEY 兼容
        gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if gemini_key:
            os.environ["GEMINI_API_KEY"] = gemini_key

        # 使用 LiteLLM 的模型字符串
        self.llm = f"gemini/{model_name}"

        # 创建CrewAI代理
        self.agent = Agent(
            role="学术主题分析专家",
            goal="从多篇文献中挖掘共同主题、争议点和研究空白",
            backstory="""您是一位学术元分析专家，擅长从多篇相关文献中识别模式和趋势。
            您的任务是综合分析多篇文献，找出共同的研究主题、方法论差异、理论分歧，
            并基于这些分析提出有价值的研究空白和创新性研究问题。""",
            llm=self.llm,
            verbose=True
        )

    async def execute(self, literature_summaries: List[LiteratureSummary]) -> ThemeAnalysis:
        """
        执行主题挖掘

        Args:
            literature_summaries: 文献总结列表

        Returns:
            主题分析结果
        """
        try:
            # 构建综合分析提示词
            analysis_prompt = self._build_theme_analysis_prompt(literature_summaries)

            # 创建任务
            task = Task(
                description=analysis_prompt,
                agent=self.agent,
                expected_output="""请按以下JSON格式返回分析结果：
                {
                    "common_themes": ["主题1", "主题2", "主题3"],
                    "controversies": ["争议点1", "争议点2"],
                    "research_gaps": ["研究空白1", "研究空白2"],
                    "proposed_research_question": "具体的研究问题描述"
                }"""
            )

            # 创建Crew并执行
            crew = Crew(
                agents=[self.agent],
                tasks=[task],
                verbose=True
            )

            result = await asyncio.get_event_loop().run_in_executor(None, crew.kickoff)

            # 解析结果
            return self._parse_theme_result(str(result))

        except Exception as e:
            print(f"主题挖掘失败: {str(e)}")
            return ThemeAnalysis(
                common_themes=["分析失败"],
                controversies=["分析失败"],
                research_gaps=["分析失败"],
                proposed_research_question="分析失败，无法提出研究问题"
            )

    def _build_theme_analysis_prompt(self, summaries: List[LiteratureSummary]) -> str:
        """构建主题分析提示词"""
        # 构建文献总结的结构化表示
        literature_text = ""
        for i, summary in enumerate(summaries, 1):
            literature_text += f"""
文献 {i} ({summary.source_id}):
- 研究背景: {summary.research_background}
- 研究方法: {summary.research_methods}
- 核心发现: {summary.core_findings}
- 主要论点: {summary.main_arguments}
- 创新贡献: {summary.innovations}
- 局限性: {summary.limitations}
- 未来方向: {summary.future_directions}

"""

        prompt = f"""现在你拥有以上{len(summaries)}篇文献的总结。请扮演一名资深学者，对这些文献进行综合性比较分析。

请首先归纳这多篇文献共同关注的核心学术主题。

接着，分析它们在不同研究方法、理论立场或结论上存在的主要分歧与争议。

最后，基于以上分析，请提出一个值得深入探索的研究空白，并据此设计一个新颖、具体、可操作的研究问题，作为一篇新论文的立论基础。

文献总结：
{literature_text}

请确保您的分析：
1. 基于文献的实际内容
2. 识别真正的共同主题而非表面相似
3. 指出实质性分歧而非细节差异
4. 提出有创新价值的研究空白"""

        return prompt

    def _parse_theme_result(self, result: str) -> ThemeAnalysis:
        """
        解析主题分析结果

        Args:
            result: 分析结果字符串

        Returns:
            结构化的主题分析
        """
        try:
            import json
            import re

            # 查找JSON模式
            json_match = re.search(r'\{.*\}', result, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                data = json.loads(json_str)

                return ThemeAnalysis(
                    common_themes=data.get('common_themes', []),
                    controversies=data.get('controversies', []),
                    research_gaps=data.get('research_gaps', []),
                    proposed_research_question=data.get('proposed_research_question', '')
                )
            else:
                # 手动解析
                return self._manual_parse_theme_result(result)

        except Exception as e:
            print(f"解析主题结果失败: {str(e)}")
            return self._manual_parse_theme_result(result)

    def _manual_parse_theme_result(self, result: str) -> ThemeAnalysis:
        """手动解析主题分析结果"""
        lines = result.split('\n')
        sections = {
            'common_themes': [],
            'controversies': [],
            'research_gaps': [],
            'proposed_research_question': ''
        }

        current_section = None
        for line in lines:
            line = line.strip()
            if not line:
                continue

            # 识别章节
            if '共同主题' in line or '核心主题' in line:
                current_section = 'common_themes'
                continue
            elif '分歧' in line or '争议' in line:
                current_section = 'controversies'
                continue
            elif '研究空白' in line or '空白' in line:
                current_section = 'research_gaps'
                continue
            elif '研究问题' in line or '研究空白' in line:
                current_section = 'proposed_research_question'
                continue

            # 收集内容
            if current_section:
                if current_section == 'proposed_research_question':
                    if not sections[current_section]:  # 只取第一个
                        sections[current_section] = line
                else:
                    # 检查是否是列表项
                    if line.startswith('-') or line.startswith('•') or re.match(r'^\d+\.', line):
                        content = line.lstrip('-•123456789. ').strip()
                        if content:
                            sections[current_section].append(content)
                    elif len(sections[current_section]) == 0:  # 如果还没有内容，直接添加
                        sections[current_section].append(line)

        return ThemeAnalysis(
            common_themes=sections['common_themes'] if sections['common_themes'] else ['未提取到共同主题'],
            controversies=sections['controversies'] if sections['controversies'] else ['未提取到争议点'],
            research_gaps=sections['research_gaps'] if sections['research_gaps'] else ['未提取到研究空白'],
            proposed_research_question=sections['proposed_research_question'] or '未提出具体研究问题'
        )
