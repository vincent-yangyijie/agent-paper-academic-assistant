# Agent Paper - AI学术论文写作助手

基于智能学术专家方法论的5步论文写作系统，将多篇文献系统性地整合为高质量学术论文。

## 📖 项目简介

Agent Paper是一个基于大型语言模型的智能学术研究助手，严格遵循"智能学术专家"文档中提出的5步方法论：

1. **文献准备与深度阅读** - 快速提取并总结单篇文献的核心信息
2. **主题挖掘与论文立意** - 识别共同主题、争议点与研究空白
3. **搭建论文逻辑框架** - 基于研究问题构建详细的论文提纲
4. **分章节辅助撰写** - 生成内容翔实、引证规范的段落草稿
5. **批判性修订与学术润色** - 进行语言、逻辑和学术规范的检查与提升

## 🏗️ 系统架构

```
Agent Paper
├── 📁 models/           # 数据模型
│   └── paper.py        # 论文相关数据结构
├── 📁 agents/          # AI代理模块
│   ├── literature_analyzer.py     # 文献分析代理
│   ├── theme_miner.py            # 主题挖掘代理
│   ├── framework_builder.py      # 框架构建代理
│   ├── content_generator.py      # 内容生成代理
│   └── revision_specialist.py    # 修订专家代理
├── 📁 utils/           # 工具模块
│   └── document_processor.py     # 文档处理工具
├── main.py             # FastAPI Web服务
├── test_tmt_demo.py    # TMT文献演示脚本
└── requirements.txt    # 依赖包列表
```

## 🚀 快速开始

### 1. 环境准备

```bash
# 安装依赖
pip install -r requirements.txt

# 设置Google Gemini API密钥
export GOOGLE_API_KEY="your-google-api-key"
```

### 2. 运行演示

```bash
# 运行TMT文献分析演示
python test_tmt_demo.py
```

### 3. 启动Web服务

```bash
# 启动FastAPI服务器
python main.py
```

服务将在 `http://localhost:8000` 启动，提供以下API端点：

- `POST /upload-literature` - 上传文献文件
- `POST /execute-step` - 执行指定步骤
- `GET /paper-state/{session_id}` - 获取论文状态

## 📚 使用示例

### 基本使用流程

```python
from agents.literature_analyzer import LiteratureAnalyzerAgent
from agents.theme_miner import ThemeMinerAgent
from models.paper import LiteratureSource

# 1. 准备文献数据
sources = [
    LiteratureSource(filename="paper1.pdf", content=text1, file_type="pdf"),
    LiteratureSource(filename="paper2.pdf", content=text2, file_type="pdf")
]

# 2. 文献分析
analyzer = LiteratureAnalyzerAgent()
summaries = await analyzer.execute(sources)

# 3. 主题挖掘
miner = ThemeMinerAgent()
theme_analysis = await miner.execute(summaries)

print(f"共同主题: {theme_analysis.common_themes}")
print(f"研究问题: {theme_analysis.proposed_research_question}")
```

## 🎯 核心特性

### 📄 多格式文档支持
- PDF文档（使用PyMuPDF/PyPDF2）
- Word文档（.docx）
- 纯文本文件

### 🤖 智能代理系统
- **文献分析代理**: 提取研究背景、方法、发现、创新点等
- **主题挖掘代理**: 识别共同主题和研究空白
- **框架构建代理**: 生成逻辑严谨的论文结构
- **内容生成代理**: 撰写符合学术规范的内容
- **修订专家代理**: 进行学术润色和质量提升

### 🔍 学术质量保证
- 结构化分析方法
- 学术语言优化
- 引用格式检查
- 逻辑连贯性验证

## 📊 TMT项目演示

项目包含对Thirty Meter Telescope (TMT) 相关文献的完整分析演示：

```bash
python test_tmt_demo.py
```

该演示将处理TMT项目的18篇技术文档，展示如何：
- 分析热稳定性、光学设计、结构动力学等主题
- 识别TMT项目中的技术挑战和解决方案
- 生成综合性的技术综述框架

## 🔧 配置说明

### 环境变量
```bash
GOOGLE_API_KEY=your-google-api-key  # 必需，从 https://makersuite.google.com/app/apikey 获取
MODEL_NAME=gemini-pro  # 可选，默认gemini-pro
```

### 依赖包
- `crewai` - 多代理协作框架
- `langchain` - LLM应用框架
- `fastapi` - Web框架
- `PyMuPDF` - PDF处理
- `python-docx` - Word文档处理

## 📈 扩展功能

### 计划中的功能
- [ ] 支持更多文档格式（LaTeX、Markdown）
- [ ] 集成参考文献管理（Zotero、Mendeley）
- [ ] 添加向量数据库用于文献检索
- [ ] 支持多语言学术写作
- [ ] 集成学术质量评估模型

### 自定义扩展
系统采用模块化设计，可以轻松添加新的代理或扩展现有功能。

## ⚖️ 学术诚信声明

**重要提醒**: Agent Paper是学术研究的辅助工具，最终的学术判断、创造性思考和写作质量仍需由人类研究者负责。系统生成的内容应经过仔细审核，确保：

- 引用准确无误
- 观点客观公正
- 原创性符合学术规范
- 逻辑论证严谨充分

## 📄 许可证

本项目遵循学术开源精神，旨在促进学术研究的效率提升。

## 🤝 贡献

欢迎提交Issue和Pull Request来改进系统功能和性能。

---

**基于"智能学术专家"方法论构建** | **AI赋能学术研究** | **严谨 · 高效 · 创新**
