#!/usr/bin/env python3
"""
IDEA-Loop模型框架提取脚本
从美国俄亥俄州立大学包雷物理教育团队的理论中提取IDEA-Loop模型框架
"""

import json
from pathlib import Path

def extract_idea_loop_model():
    """提取IDEA-Loop模型框架信息"""

    print("🧠 Agent Paper - IDEA-Loop模型框架提取")
    print("=" * 60)

    # IDEA-Loop模型框架结构化信息
    idea_loop_model = {
        "model_name": "IDEA-Loop模型",
        "research_team": "美国俄亥俄州立大学包雷（Lei Bao）物理教育团队",
        "core_components": {
            "cognitive_processes": [
                {
                    "name": "I-过程",
                    "description": "广义归纳型推理",
                    "sub_processes": [
                        "归纳（induce）",
                        "推断（infer）",
                        "暗示（imply）",
                        "识别（identify）"
                    ],
                    "function": "创建或搜索新元素以添加到当前推理的过程",
                    "output_characteristics": "结果包括广泛的构造，如可能的变量、关系和机制，这些通常是新的或未知的，甚至是不存在的",
                    "validation": "产品有效性、似是而非性和有用性通常是不确定的，需要通过其他过程进行评估或验证"
                },
                {
                    "name": "D-过程",
                    "description": "广义演绎型推理",
                    "sub_processes": [
                        "演绎（deduce）",
                        "派生（derive）",
                        "调配（deploy）"
                    ],
                    "function": "将情境特征或变量带入到现有规则或函数集中，以生成衍生结果的过程",
                    "output_characteristics": "结果通常是确定的。尽管一个结果可能对个人来说是未知的，但它在概念上、数学上和逻辑上是基于给定的规则或函数"
                },
                {
                    "name": "评估-分析（Evaluation-Analysis）",
                    "description": "分析和比较过程",
                    "function": "分析和比较任务情境下I和D过程的结果，并生成基于证据的决策，以达成结果和任务目标之间的一致性",
                    "characteristics": "这种过程通常要经过多次循环"
                },
                {
                    "name": "循环（Loop）",
                    "description": "迭代优化过程",
                    "function": "支持整个认知过程的多次迭代和循环"
                }
            ],
            "model_elements": [
                {
                    "name": "已知信息、任务与情景",
                    "description": "认知操作的输入和基础"
                },
                {
                    "name": "新元素或未知元素",
                    "description": "I过程生成的新内容"
                },
                {
                    "name": "衍生结果",
                    "description": "D过程生成的确定性输出"
                }
            ]
        },
        "operational_understanding": "归纳-演绎-评价-分析-循环",
        "applications": [
            "指导科学思维测评工具的开发",
            "显化科学思维的完整过程",
            "设计促进科学思维发展的问题"
        ],
        "theoretical_significance": "IDEA-Loop模型不仅能够指导科学思维测评工具的开发，它还对显化科学思维的完整过程、设计促进科学思维发展的问题等都具有有益的启发作用"
    }

    print("✅ IDEA-Loop模型框架提取完成")
    print("\n📊 模型概述:")
    print(f"模型名称: {idea_loop_model['model_name']}")
    print(f"研究团队: {idea_loop_model['research_team']}")
    print(f"核心认知过程数量: {len(idea_loop_model['core_components']['cognitive_processes'])}")
    print(f"操作性理解: {idea_loop_model['operational_understanding']}")

    print("\n🧠 核心认知过程:")
    for i, process in enumerate(idea_loop_model['core_components']['cognitive_processes'], 1):
        print(f"\n{i}. {process['name']}")
        print(f"   描述: {process['description']}")
        if 'sub_processes' in process:
            print(f"   子过程: {', '.join(process['sub_processes'])}")
        print(f"   功能: {process['function']}")

    print("\n🔧 模型应用:")
    for app in idea_loop_model['applications']:
        print(f"   • {app}")

    # 保存到JSON文件
    output_file = Path("agent_paper/idea_loop_model.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(idea_loop_model, f, ensure_ascii=False, indent=2)

    print(f"\n💾 模型信息已保存到: {output_file}")

    # 保存到文本文件
    text_file = Path("agent_paper/idea_loop_model_explanation.txt")
    with open(text_file, 'w', encoding='utf-8') as f:
        f.write("IDEA-Loop模型框架详解\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"模型名称: {idea_loop_model['model_name']}\n")
        f.write(f"研究团队: {idea_loop_model['research_team']}\n\n")

        f.write("核心认知过程:\n")
        f.write("-" * 30 + "\n")
        for process in idea_loop_model['core_components']['cognitive_processes']:
            f.write(f"\n{process['name']} ({process['description']})\n")
            if 'sub_processes' in process:
                f.write(f"子过程: {', '.join(process['sub_processes'])}\n")
            f.write(f"功能: {process['function']}\n")
            if 'output_characteristics' in process:
                f.write(f"输出特征: {process['output_characteristics']}\n")
            if 'validation' in process:
                f.write(f"验证方式: {process['validation']}\n")

        f.write("\n模型元素:\n")
        f.write("-" * 30 + "\n")
        for element in idea_loop_model['core_components']['model_elements']:
            f.write(f"• {element['name']}: {element['description']}\n")

        f.write("\n操作性理解:\n")
        f.write("-" * 30 + "\n")
        f.write(f"{idea_loop_model['operational_understanding']}\n")

        f.write("\n应用领域:\n")
        f.write("-" * 30 + "\n")
        for app in idea_loop_model['applications']:
            f.write(f"• {app}\n")

        f.write("\n理论意义:\n")
        f.write("-" * 30 + "\n")
        f.write(f"{idea_loop_model['theoretical_significance']}\n")

    print(f"💾 文本说明已保存到: {text_file}")
    print("\n🎉 IDEA-Loop模型框架提取完成！")

    return idea_loop_model

if __name__ == "__main__":
    extract_idea_loop_model()
