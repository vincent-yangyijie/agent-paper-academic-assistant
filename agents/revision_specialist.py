"""
修订专家代理
基于智能学术专家方法论的第五步：批判性修订与学术润色
"""

from typing import List
import asyncio
import os
from crewai import Agent, Task, Crew

from models.paper import ContentDraft, RevisionResult

class GeminiLLM:
    """占位类（保留历史结构，不再直接使用）"""
    def __init__(self, model_name: str = "gemini-2.0-flash"):
        self.model_name = model_name

class RevisionSpecialistAgent:
    """修订专家代理类"""

    def __init__(self, model_name: str = "gemini-2.0-flash"):
        """初始化代理"""
        # 设置 GEMINI_API_KEY 兼容
        gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if gemini_key:
            os.environ["GEMINI_API_KEY"] = gemini_key

        # 使用 LiteLLM 的模型字符串
        self.llm = f"gemini/{model_name}"

        self.agent = Agent(
            role="学术审稿专家",
            goal="对学术内容进行批判性审查和润色改进",
            backstory="""您是一位资深的学术期刊审稿人，擅长识别学术写作中的问题并提出改进建议。
            您的任务是对论文草稿进行全面审查，从逻辑、语言、学术规范等多个维度进行优化。""",
            llm=self.llm,
            verbose=True
        )

    async def execute(self, drafts: List[ContentDraft], content: str = None) -> List[RevisionResult]:
        """执行修订"""
        try:
            results = []

            if content:
                # 修订特定内容
                result = await self._revise_content(content)
                results.append(result)
            else:
                # 修订所有草稿
                for draft in drafts:
                    result = await self._revise_draft(draft)
                    results.append(result)

            return results

        except Exception as e:
            print(f"修订失败: {str(e)}")
            return [RevisionResult(
                original_content=content or "无内容",
                revised_content="修订失败",
                improvements=["系统错误"],
                academic_score=0.0
            )]

    async def _revise_draft(self, draft: ContentDraft) -> RevisionResult:
        """修订草稿"""
        return await self._revise_content(draft.content)

    async def _revise_content(self, content: str) -> RevisionResult:
        """修订内容"""
        try:
            prompt = self._build_revision_prompt(content)

            task = Task(
                description=prompt,
                agent=self.agent,
                expected_output="""请返回JSON格式的修订结果：
                {
                    "revised_content": "修改后的内容",
                    "improvements": ["改进点1", "改进点2"],
                    "academic_score": 0.85
                }"""
            )

            crew = Crew(agents=[self.agent], tasks=[task], verbose=True)
            result = await asyncio.get_event_loop().run_in_executor(None, crew.kickoff)

            return self._parse_revision_result(str(result), content)

        except Exception as e:
            return RevisionResult(
                original_content=content,
                revised_content=content,  # 返回原文
                improvements=[f"修订失败: {str(e)}"],
                academic_score=0.5
            )

    def _build_revision_prompt(self, content: str) -> str:
        """构建修订提示词"""
        prompt = f"""请扮演期刊审稿人，对以下学术段落进行全面审查和润色：

{content}

请从以下维度进行检查和优化：

1. 逻辑流畅性：句与句、段与段之间的衔接是否自然？论证链条是否严密？
2. 学术表达：将口语化、模糊的表述替换为精准、正式的学术语言
3. 语法与格式：修正任何语法错误和标点误用
4. 学术规范：确保引用格式正确，术语使用准确
5. 内容完整性：检查是否有遗漏的重要信息或论证

请直接输出优化后的段落，并简要说明主要修改之处。"""

        return prompt

    def _parse_revision_result(self, result: str, original_content: str) -> RevisionResult:
        """解析修订结果"""
        try:
            import json
            import re

            json_match = re.search(r'\{.*\}', result, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                return RevisionResult(
                    original_content=original_content,
                    revised_content=data.get('revised_content', result),
                    improvements=data.get('improvements', []),
                    academic_score=data.get('academic_score', 0.8)
                )
            else:
                # 提取修订后的内容
                return RevisionResult(
                    original_content=original_content,
                    revised_content=result,
                    improvements=["内容已优化"],
                    academic_score=0.8
                )
        except:
            return RevisionResult(
                original_content=original_content,
                revised_content=result,
                improvements=["自动优化"],
                academic_score=0.7
            )
