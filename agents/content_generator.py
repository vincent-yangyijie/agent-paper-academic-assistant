"""
内容生成代理
基于智能学术专家方法论的第四步：分章节辅助撰写
"""

from typing import List, Optional
import asyncio
import os
from crewai import Agent, Task, Crew

from models.paper import PaperFramework, ContentDraft

class GeminiLLM:
    """占位类（保留历史结构，不再直接使用）"""
    def __init__(self, model_name: str = "gemini-2.0-flash"):
        self.model_name = model_name

class ContentGeneratorAgent:
    """内容生成代理类"""

    def __init__(self, model_name: str = "gemini-2.0-flash"):
        """初始化代理"""
        # 设置 GEMINI_API_KEY 兼容
        gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if gemini_key:
            os.environ["GEMINI_API_KEY"] = gemini_key

        # 使用 LiteLLM 的模型字符串
        self.llm = f"gemini/{model_name}"

        self.agent = Agent(
            role="学术写作专家",
            goal="生成高质量的学术内容和段落",
            backstory="""您是一位专业的学术写作专家，擅长撰写逻辑严谨、论证充分的学术内容。
            您的任务是根据论文框架和具体要求，生成符合学术规范的内容，
            确保引用准确，论证充分。""",
            llm=self.llm,
            verbose=True
        )

    async def execute(self, framework: PaperFramework, chapter: Optional[str] = None) -> List[ContentDraft]:
        """执行内容生成"""
        try:
            drafts = []
            chapters_to_generate = [chapter] if chapter else list(framework.outline.keys())

            for chap in chapters_to_generate:
                if chap in framework.outline:
                    draft = await self._generate_chapter_content(framework, chap)
                    drafts.append(draft)

            return drafts

        except Exception as e:
            print(f"内容生成失败: {str(e)}")
            return [ContentDraft(
                chapter="错误",
                content="内容生成失败",
                references=[],
                citations=[]
            )]

    async def _generate_chapter_content(self, framework: PaperFramework, chapter: str) -> ContentDraft:
        """生成章节内容"""
        try:
            prompt = self._build_content_prompt(framework, chapter)

            task = Task(
                description=prompt,
                agent=self.agent,
                expected_output="生成学术内容，要求包含引用和论证"
            )

            crew = Crew(agents=[self.agent], tasks=[task], verbose=True)
            result = await asyncio.get_event_loop().run_in_executor(None, crew.kickoff)

            return ContentDraft(
                chapter=chapter,
                content=str(result),
                references=["参考文献1", "参考文献2"],  # 简化处理
                citations=[{"text": "示例引用", "source": "文献1"}]
            )

        except Exception as e:
            return ContentDraft(
                chapter=chapter,
                content=f"生成章节 {chapter} 失败: {str(e)}",
                references=[],
                citations=[]
            )

    def _build_content_prompt(self, framework: PaperFramework, chapter: str) -> str:
        """构建内容生成提示词"""
        requirements = framework.section_requirements.get(chapter, [])
        refs = framework.literature_references.get(chapter, [])

        prompt = f"""请根据论文框架，为"{chapter}"章节撰写内容。

章节描述：{framework.outline.get(chapter, '')}
具体要求：{', '.join(requirements)}
相关文献：{refs}

写作要求：
1. 逻辑严谨，论证充分
2. 使用学术语言
3. 适当引用相关文献
4. 确保内容与研究问题相关：{framework.research_question}

请生成完整、连贯的学术段落。"""

        return prompt
