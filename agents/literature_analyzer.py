"""
文献分析代理
基于智能学术专家方法论的第一步：文献准备与深度阅读
"""

from typing import List, Dict, Any
import asyncio
import os
from crewai import Agent, Task, Crew
 

from models.paper import LiteratureSource, LiteratureSummary

class GeminiLLM:
    """占位类（保留历史结构，不再直接使用）"""
    def __init__(self, model_name: str = "gemini-2.0-flash"):
        self.model_name = model_name

class LiteratureAnalyzerAgent:
    """文献分析代理类"""

    def __init__(self, model_name: str = "gemini-2.0-flash"):
        """初始化代理"""
        # 将 GOOGLE_API_KEY 兼容映射到 GEMINI_API_KEY（LiteLLM 使用）
        gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if gemini_key:
            os.environ["GEMINI_API_KEY"] = gemini_key

        # 使用 LiteLLM 字符串模型名，避免版本兼容问题
        self.llm = f"gemini/{model_name}"

        # 创建CrewAI代理
        self.agent = Agent(
            role="学术文献分析专家",
            goal="对学术文献进行深度分析和结构化总结",
            backstory="""您是一位资深的学术研究者，擅长快速阅读和分析学术文献。
            您的任务是对每一篇文献进行系统性的分析，提取关键信息，并以结构化的方式呈现。
            您注重学术准确性和客观性，确保总结既全面又精炼。""",
            llm=self.llm,
            verbose=True
        )

    async def execute(self, literature_sources: List[LiteratureSource]) -> List[LiteratureSummary]:
        """
        执行文献分析

        Args:
            literature_sources: 文献源列表

        Returns:
            文献总结列表
        """
        summaries = []

        for source in literature_sources:
            try:
                summary = await self._analyze_single_literature(source)
                summaries.append(summary)
                print(f"完成文献分析: {source.filename}")
            except Exception as e:
                print(f"分析文献 {source.filename} 时出错: {str(e)}")
                # 创建一个基本的总结以避免完全失败
                summary = LiteratureSummary(
                    source_id=source.filename,
                    research_background="分析失败",
                    research_methods="分析失败",
                    core_findings="分析失败",
                    main_arguments="分析失败",
                    innovations="分析失败",
                    limitations="分析失败",
                    future_directions="分析失败"
                )
                summaries.append(summary)

        return summaries

    async def _analyze_single_literature(self, source: LiteratureSource) -> LiteratureSummary:
        """
        分析单篇文献

        Args:
            source: 文献源

        Returns:
            文献总结
        """
        # 构建分析提示词
        analysis_prompt = self._build_analysis_prompt(source.content)

        # 创建任务
        task = Task(
            description=analysis_prompt,
            agent=self.agent,
            expected_output="""请按以下JSON格式返回分析结果：
            {
                "title": "文献标题",
                "authors": ["作者1", "作者2"],
                "year": 2023,
                "research_background": "研究背景描述",
                "research_methods": "研究方法描述",
                "core_findings": "核心发现描述",
                "main_arguments": "主要论点描述",
                "innovations": "创新贡献描述",
                "limitations": "局限性描述",
                "future_directions": "未来研究方向描述"
            }"""
        )

        # 创建Crew并执行
        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            verbose=True
        )

        try:
            result = await asyncio.get_event_loop().run_in_executor(None, crew.kickoff)
            # 解析结果
            return self._parse_analysis_result(str(result), source.filename)
        except Exception as e:
            print(f"Crew执行失败: {str(e)}")
            # 返回默认总结
            return LiteratureSummary(
                source_id=source.filename,
                research_background="Crew执行失败，无法分析",
                research_methods="Crew执行失败，无法分析",
                core_findings="Crew执行失败，无法分析",
                main_arguments="Crew执行失败，无法分析",
                innovations="Crew执行失败，无法分析",
                limitations="Crew执行失败，无法分析",
                future_directions="Crew执行失败，无法分析"
            )

    def _build_analysis_prompt(self, content: str) -> str:
        """构建分析提示词"""
        # 截取内容的前2000字符以避免token限制
        truncated_content = content[:2000] + "..." if len(content) > 2000 else content

        prompt = f"""请扮演一个学术助理。请针对以下文献内容进行深度总结。请严格按以下五个维度，以结构化的方式呈现：

文献内容：
{truncated_content}

请分析并提取以下信息：

1. 研究背景与核心问题：这篇文献研究什么问题？背景是什么？
2. 研究方法与理论框架：使用了什么方法？理论基础是什么？
3. 核心发现与主要论点：发现了什么？主要结论是什么？
4. 作者提出的创新与贡献：这篇文献的创新点在哪里？
5. 本文的局限性或未来研究方向：有什么不足？建议未来研究什么？

请确保总结准确、精炼，并基于文献的实际内容进行分析。"""

        return prompt

    def _parse_analysis_result(self, result: str, source_id: str) -> LiteratureSummary:
        """
        解析分析结果

        Args:
            result: 分析结果字符串
            source_id: 文献源ID

        Returns:
            结构化的文献总结
        """
        try:
            # 尝试提取JSON部分
            import json
            import re

            # 查找JSON模式
            json_match = re.search(r'\{.*\}', result, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                data = json.loads(json_str)

                return LiteratureSummary(
                    source_id=source_id,
                    title=data.get('title'),
                    authors=data.get('authors', []),
                    year=data.get('year'),
                    research_background=data.get('research_background', ''),
                    research_methods=data.get('research_methods', ''),
                    core_findings=data.get('core_findings', ''),
                    main_arguments=data.get('main_arguments', ''),
                    innovations=data.get('innovations', ''),
                    limitations=data.get('limitations', ''),
                    future_directions=data.get('future_directions', '')
                )
            else:
                # 如果没有找到JSON，尝试手动解析
                return self._manual_parse_result(result, source_id)

        except Exception as e:
            print(f"解析结果失败: {str(e)}")
            return self._manual_parse_result(result, source_id)

    def _manual_parse_result(self, result: str, source_id: str) -> LiteratureSummary:
        """手动解析分析结果"""
        # 简单的文本解析逻辑
        lines = result.split('\n')
        sections = {}

        current_section = None
        for line in lines:
            line = line.strip()
            if '研究背景' in line or '背景' in line:
                current_section = 'research_background'
                sections[current_section] = line
            elif '研究方法' in line or '方法' in line:
                current_section = 'research_methods'
                sections[current_section] = line
            elif '核心发现' in line or '发现' in line:
                current_section = 'core_findings'
                sections[current_section] = line
            elif '主要论点' in line or '论点' in line:
                current_section = 'main_arguments'
                sections[current_section] = line
            elif '创新' in line or '贡献' in line:
                current_section = 'innovations'
                sections[current_section] = line
            elif '局限性' in line or '不足' in line:
                current_section = 'limitations'
                sections[current_section] = line
            elif '未来' in line or '研究方向' in line:
                current_section = 'future_directions'
                sections[current_section] = line
            elif current_section and line:
                sections[current_section] += ' ' + line

        return LiteratureSummary(
            source_id=source_id,
            research_background=sections.get('research_background', '未提取到'),
            research_methods=sections.get('research_methods', '未提取到'),
            core_findings=sections.get('core_findings', '未提取到'),
            main_arguments=sections.get('main_arguments', '未提取到'),
            innovations=sections.get('innovations', '未提取到'),
            limitations=sections.get('limitations', '未提取到'),
            future_directions=sections.get('future_directions', '未提取到')
        )
