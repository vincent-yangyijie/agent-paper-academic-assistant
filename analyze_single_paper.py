#!/usr/bin/env python3
"""
单篇论文分析脚本
分析指定的学术论文文件
"""

import asyncio
import os
from pathlib import Path

from utils.document_processor import DocumentProcessor
from agents.literature_analyzer import LiteratureAnalyzerAgent
from models.paper import LiteratureSource

async def analyze_single_paper(pdf_path: str):
    """分析单篇论文"""
    print("🚀 Agent Paper - 单篇论文分析")
    print("=" * 50)

    # 检查文件是否存在
    pdf_file = Path(pdf_path)
    if not pdf_file.exists():
        print(f"❌ 文件不存在: {pdf_path}")
        return

    print(f"📄 分析论文: {pdf_file.name}")

    # 1. 处理文档
    print("\n📚 第一步：处理文档...")
    processor = DocumentProcessor()

    try:
        with open(pdf_file, 'rb') as f:
            content = f.read()

        text_content = processor.process_file(content, pdf_file.name)
        source = LiteratureSource(
            filename=pdf_file.name,
            content=text_content,
            file_type='pdf'
        )

        print(f"✅ 文档处理完成，文本长度: {len(text_content)} 字符")

    except Exception as e:
        print(f"❌ 文档处理失败: {str(e)}")
        return

    # 2. 文献分析
    print("\n🔍 第二步：文献深度分析...")
    analyzer = LiteratureAnalyzerAgent()
    summaries = await analyzer.execute([source])

    if summaries:
        summary = summaries[0]
        print("✅ 文献分析完成")
        print("\n📊 分析结果:")
        print(f"标题: {summary.title or '未提取'}")
        print(f"作者: {', '.join(summary.authors) if summary.authors else '未提取'}")
        print(f"年份: {summary.year or '未提取'}")
        print(f"\n研究背景:\n{summary.research_background}")
        print(f"\n研究方法:\n{summary.research_methods}")
        print(f"\n核心发现:\n{summary.core_findings}")
        print(f"\n主要论点:\n{summary.main_arguments}")
        print(f"\n创新贡献:\n{summary.innovations}")
        print(f"\n局限性:\n{summary.limitations}")
        print(f"\n未来方向:\n{summary.future_directions}")

        # 保存结果到文件
        output_file = pdf_file.parent / f"{pdf_file.stem}_analysis.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"论文分析结果: {pdf_file.name}\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"标题: {summary.title or '未提取'}\n")
            f.write(f"作者: {', '.join(summary.authors) if summary.authors else '未提取'}\n")
            f.write(f"年份: {summary.year or '未提取'}\n\n")
            f.write(f"研究背景:\n{summary.research_background}\n\n")
            f.write(f"研究方法:\n{summary.research_methods}\n\n")
            f.write(f"核心发现:\n{summary.core_findings}\n\n")
            f.write(f"主要论点:\n{summary.main_arguments}\n\n")
            f.write(f"创新贡献:\n{summary.innovations}\n\n")
            f.write(f"局限性:\n{summary.limitations}\n\n")
            f.write(f"未来方向:\n{summary.future_directions}\n")

        print(f"\n💾 分析结果已保存到: {output_file}")

    else:
        print("❌ 文献分析失败")

    print("\n🎉 论文分析完成！")

if __name__ == "__main__":
    # 检查Google API密钥
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  未设置GOOGLE_API_KEY环境变量，使用测试配置")
        os.environ["GOOGLE_API_KEY"] = "AIzaSyCxaUNsUN9I9aTJImYdlVIa22xLoeEBN9k"
    else:
        print("✅ 已设置GOOGLE_API_KEY环境变量")

    # 设置OpenAI API密钥为dummy值以满足CrewAI要求
    if not os.getenv("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = "dummy-key-for-crewai"

    # 分析指定的论文
    paper_path = r"G:\Cursor folder\Paper\TMT\指向知识整合的物理深度学习研究_童大振.pdf"
    asyncio.run(analyze_single_paper(paper_path))
