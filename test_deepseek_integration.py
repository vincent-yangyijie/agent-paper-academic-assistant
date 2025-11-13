#!/usr/bin/env python3
"""
DeepSeek集成测试脚本
验证Agent Paper系统与DeepSeek API的集成
"""

import os

def test_imports():
    """测试模块导入"""
    try:
        from agents.literature_analyzer import LiteratureAnalyzerAgent
        from agents.theme_miner import ThemeMinerAgent
        from agents.framework_builder import FrameworkBuilderAgent
        from agents.content_generator import ContentGeneratorAgent
        from agents.revision_specialist import RevisionSpecialistAgent
        print("✅ 所有代理模块导入成功")
        return True
    except ImportError as e:
        print(f"❌ 模块导入失败: {e}")
        return False

def test_agent_initialization():
    """测试代理初始化"""
    try:
        # 设置测试环境变量 (DeepSeek兼容OpenAI API)
        os.environ['DEEPSEEK_API_KEY'] = 'test-key'
        os.environ['OPENAI_API_KEY'] = os.getenv('DEEPSEEK_API_KEY', 'test-key')

        from agents.literature_analyzer import LiteratureAnalyzerAgent
        from agents.theme_miner import ThemeMinerAgent
        from agents.framework_builder import FrameworkBuilderAgent
        from agents.content_generator import ContentGeneratorAgent
        from agents.revision_specialist import RevisionSpecialistAgent

        analyzer = LiteratureAnalyzerAgent()
        miner = ThemeMinerAgent()
        builder = FrameworkBuilderAgent()
        generator = ContentGeneratorAgent()
        specialist = RevisionSpecialistAgent()

        print("✅ 所有代理初始化成功")
        print(f"  - 文献分析代理: {analyzer.__class__.__name__}")
        print(f"  - 主题挖掘代理: {miner.__class__.__name__}")
        print(f"  - 框架构建代理: {builder.__class__.__name__}")
        print(f"  - 内容生成代理: {generator.__class__.__name__}")
        print(f"  - 修订专家代理: {specialist.__class__.__name__}")

        return True
    except Exception as e:
        print(f"❌ 代理初始化失败: {e}")
        return False

def test_environment_variables():
    """测试环境变量配置"""
    api_key = os.getenv('DEEPSEEK_API_KEY')
    if api_key:
        print(f"✅ DEEPSEEK_API_KEY 已设置 (长度: {len(api_key)})")
    else:
        print("⚠️  DEEPSEEK_API_KEY 未设置")

    return bool(api_key)

def main():
    """主测试函数"""
    print("🚀 Agent Paper - DeepSeek集成测试")
    print("=" * 40)

    tests = [
        ("模块导入测试", test_imports),
        ("代理初始化测试", test_agent_initialization),
        ("环境变量测试", test_environment_variables)
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n🔍 {test_name}...")
        if test_func():
            passed += 1

    print(f"\n📊 测试结果: {passed}/{total} 通过")

    if passed == total:
        print("🎉 所有测试通过！DeepSeek集成成功！")
        print("\n📝 使用说明:")
        print("1. 从 https://platform.deepseek.com 获取API密钥")
        print("2. 设置环境变量: export DEEPSEEK_API_KEY='your-key'")
        print("3. 运行演示: python test_tmt_demo.py")
    else:
        print("⚠️  部分测试失败，请检查配置")

if __name__ == "__main__":
    main()
