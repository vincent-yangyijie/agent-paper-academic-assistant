#!/usr/bin/env python3
"""
TMT文献分析演示脚本
演示Agent Paper系统如何处理TMT相关文献
"""

import asyncio
import os
from pathlib import Path

from utils.document_processor import DocumentProcessor
from agents.literature_analyzer import LiteratureAnalyzerAgent
from agents.theme_miner import ThemeMinerAgent
from agents.framework_builder import FrameworkBuilderAgent
from agents.content_generator import ContentGeneratorAgent
from agents.revision_specialist import RevisionSpecialistAgent
from models.paper import LiteratureSource

async def main():
    """主函数：演示Agent Paper处理TMT文献"""
    print("🚀 Agent Paper - TMT文献分析演示")
    print("=" * 50)

    # 1. 加载TMT文献
    print("\n📚 第一步：加载TMT文献...")
    # 使用绝对路径确保能找到TMT目录
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    tmt_dir = project_root / "TMT"
    print(f"🔍 查找TMT目录: {tmt_dir}")
    literature_sources = []

    if not tmt_dir.exists():
        print(f"❌ TMT目录不存在: {tmt_dir}")
        return

    processor = DocumentProcessor()

    # 加载前5个PDF文件作为演示
    pdf_files = list(tmt_dir.glob("*.pdf"))[:5]

    for pdf_file in pdf_files:
        try:
            print(f"  正在处理: {pdf_file.name}")
            with open(pdf_file, 'rb') as f:
                content = f.read()

            text_content = processor.process_file(content, pdf_file.name)
            source = LiteratureSource(
                filename=pdf_file.name,
                content=text_content,
                file_type='pdf'
            )
            literature_sources.append(source)

        except Exception as e:
            print(f"  ❌ 处理 {pdf_file.name} 失败: {str(e)}")

    print(f"✅ 成功加载 {len(literature_sources)} 个文献")

    # 2. 文献分析
    print("\n🔍 第二步：文献深度分析...")
    analyzer = LiteratureAnalyzerAgent()
    summaries = await analyzer.execute(literature_sources)

    print(f"✅ 完成 {len(summaries)} 篇文献的分析")

    # 显示部分分析结果
    for i, summary in enumerate(summaries[:2]):  # 只显示前2个
        print(f"\n文献 {i+1}: {summary.source_id}")
        print(f"  核心发现: {summary.core_findings[:100]}...")
        print(f"  创新贡献: {summary.innovations[:100]}...")

    # 3. 主题挖掘
    print("\n🎯 第三步：主题挖掘与研究空白识别...")
    theme_miner = ThemeMinerAgent()
    theme_analysis = await theme_miner.execute(summaries)

    print("✅ 主题分析完成")
    print(f"共同主题: {theme_analysis.common_themes}")
    print(f"主要争议: {theme_analysis.controversies[:2]}")  # 只显示前2个
    print(f"研究空白: {theme_analysis.research_gaps[:2]}")  # 只显示前2个
    print(f"提出研究问题: {theme_analysis.proposed_research_question}")

    # 4. 框架构建
    print("\n📋 第四步：论文框架构建...")
    framework_builder = FrameworkBuilderAgent()
    paper_framework = await framework_builder.execute(theme_analysis)

    print("✅ 论文框架构建完成")
    print(f"研究问题: {paper_framework.research_question}")
    print(f"论文结构: {list(paper_framework.outline.keys())}")

    # 5. 内容生成演示（可选）
    print("\n✍️ 第五步：内容生成演示...")
    content_generator = ContentGeneratorAgent()
    drafts = []

    # 只生成引言部分作为演示
    if "引言" in paper_framework.outline or "Introduction" in paper_framework.outline:
        chapter_name = "引言" if "引言" in paper_framework.outline else "Introduction"
        drafts = await content_generator.execute(paper_framework, chapter_name)

        if drafts:
            print("✅ 引言内容生成完成")
            print(f"生成内容预览: {drafts[0].content[:200]}...")

    # 6. 修订演示（可选）
    print("\n🔧 第六步：学术修订演示...")
    if drafts:
        revision_specialist = RevisionSpecialistAgent()
        revisions = await revision_specialist.execute(drafts)

        if revisions:
            print("✅ 内容修订完成")
            print(f"学术质量评分: {revisions[0].academic_score}")
            print(f"改进建议: {revisions[0].improvements[:2]}")  # 只显示前2个

    print("\n🎉 Agent Paper TMT文献分析演示完成！")
    print("\n📊 总结:")
    print(f"  - 处理文献数量: {len(literature_sources)}")
    print(f"  - 识别共同主题: {len(theme_analysis.common_themes)}")
    print(f"  - 发现研究空白: {len(theme_analysis.research_gaps)}")
    print(f"  - 构建论文框架: {len(paper_framework.outline)} 章节")

if __name__ == "__main__":
    # 检查Google API密钥，如果未设置则使用默认测试密钥
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  未设置GOOGLE_API_KEY环境变量，使用测试配置")
        print("💡 如需正式使用，请设置环境变量: set GOOGLE_API_KEY=your-key")
        # 设置测试API密钥（用户提供的）
        os.environ["GOOGLE_API_KEY"] = "AIzaSyCxaUNsUN9I9aTJImYdlVIa22xLoeEBN9k"
    else:
        print("✅ 已设置GOOGLE_API_KEY环境变量")

    # 设置OpenAI API密钥为dummy值以满足CrewAI要求
    if not os.getenv("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = "dummy-key-for-crewai"

    print(f"🔑 使用Google API密钥: {os.getenv('GOOGLE_API_KEY')[:10]}...")
    asyncio.run(main())
