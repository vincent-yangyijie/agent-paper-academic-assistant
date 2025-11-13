#!/usr/bin/env python3
"""
教育学视角论文评价脚本
从教育学家角度评价论文的核心观点建设性和局限性
"""

import asyncio
import os
from pathlib import Path

from agents.revision_specialist import RevisionSpecialistAgent
from models.paper import RevisionResult

async def evaluate_paper_educationally(analysis_file: str):
    """从教育学视角评价论文"""
    print("🎓 Agent Paper - 教育学视角论文评价")
    print("=" * 50)

    # 检查分析文件是否存在
    analysis_path = Path(analysis_file)
    if not analysis_path.exists():
        print(f"❌ 分析文件不存在: {analysis_file}")
        return

    # 读取分析结果
    with open(analysis_path, 'r', encoding='utf-8') as f:
        analysis_content = f.read()

    print(f"📄 评价论文: {analysis_path.stem.replace('_analysis', '')}")

    # 构建教育学评价提示词
    evaluation_prompt = f"""请以资深教育学家的身份，对以下博士论文的核心观点进行全面评价。

论文分析内容：
{analysis_content}

请从教育学理论和实践的角度，评价该论文核心观点的建设性和局限性：

1. **理论建设性**：
   - 该论文对深度学习概念的拓展是否具有理论创新价值？
   - 提出的"科学思维+知识整合"二维框架是否符合当代教育理论？
   - 概念框架构建方法是否科学合理？

2. **实践指导性**：
   - 提出的教学策略是否具有可操作性？
   - 对高中物理教学实践的指导意义如何？
   - 是否考虑了教学环境的现实约束？

3. **方法论严谨性**：
   - 准实验研究设计是否合理？
   - 测量工具的开发和使用是否符合教育研究规范？
   - 样本选择和数据分析是否充分？

4. **教育价值**：
   - 对物理教育改革的贡献是什么？
   - 对STEM教育或核心素养培养的启示？
   - 对教师专业发展的意义？

5. **局限性和改进建议**：
   - 理论框架的适用范围？
   - 研究方法的不足之处？
   - 未来研究的方向建议？

请提供客观、建设性的评价，既肯定贡献，也指出不足。"""

    # 使用修订专家代理进行评价
    print("\n🔍 正在进行教育学评价...")
    specialist = RevisionSpecialistAgent()

    # 创建修订结果对象
    revision_result = await specialist._revise_content(evaluation_prompt)

    print("✅ 教育学评价完成")
    print("\n📊 评价结果:")
    print("=" * 50)
    print(revision_result.revised_content)
    print(f"\n学术质量评分: {revision_result.academic_score}")
    print(f"改进建议: {', '.join(revision_result.improvements)}")

    # 保存评价结果
    output_file = analysis_path.parent / f"{analysis_path.stem}_educational_evaluation.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("教育学视角论文评价\n")
        f.write("=" * 50 + "\n\n")
        f.write("原论文分析:\n")
        f.write(analysis_content + "\n\n")
        f.write("教育学评价:\n")
        f.write(revision_result.revised_content + "\n\n")
        f.write(f"学术质量评分: {revision_result.academic_score}\n")
        f.write(f"改进建议: {', '.join(revision_result.improvements)}\n")

    print(f"\n💾 评价结果已保存到: {output_file}")
    print("\n🎉 教育学评价完成！")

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

    # 评价指定的论文分析
    analysis_file = r"TMT\指向知识整合的物理深度学习研究_童大振_analysis.txt"
    asyncio.run(evaluate_paper_educationally(analysis_file))
