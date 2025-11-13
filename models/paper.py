"""
数据模型定义
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from datetime import datetime

class LiteratureSource(BaseModel):
    """文献源数据模型"""
    filename: str
    content: str
    file_type: str  # pdf, docx, txt
    metadata: Optional[Dict[str, Any]] = None
    processed_at: Optional[datetime] = None

class LiteratureSummary(BaseModel):
    """文献总结数据模型"""
    source_id: str
    title: Optional[str] = None
    authors: Optional[List[str]] = None
    year: Optional[int] = None
    research_background: str
    research_methods: str
    core_findings: str
    main_arguments: str
    innovations: str
    limitations: str
    future_directions: str

class ThemeAnalysis(BaseModel):
    """主题分析数据模型"""
    common_themes: List[str]
    controversies: List[str]
    research_gaps: List[str]
    proposed_research_question: str

class PaperFramework(BaseModel):
    """论文框架数据模型"""
    research_question: str
    outline: Dict[str, Any]  # 章节结构
    section_requirements: Dict[str, List[str]]  # 各章节要求
    literature_references: Dict[str, List[int]]  # 章节引用文献

class ContentDraft(BaseModel):
    """内容草稿数据模型"""
    chapter: str
    content: str
    references: List[str]
    citations: List[Dict[str, str]]  # 引用信息

class RevisionResult(BaseModel):
    """修订结果数据模型"""
    original_content: str
    revised_content: str
    improvements: List[str]
    academic_score: float  # 学术质量评分

class PaperState(BaseModel):
    """论文状态数据模型"""
    session_id: str
    created_at: datetime = datetime.now()
    literature_sources: List[LiteratureSource] = []
    step1_results: Optional[List[LiteratureSummary]] = None  # 文献分析结果
    step2_results: Optional[ThemeAnalysis] = None  # 主题挖掘结果
    step3_results: Optional[PaperFramework] = None  # 框架构建结果
    step4_results: Optional[List[ContentDraft]] = None  # 内容生成结果
    step5_results: Optional[List[RevisionResult]] = None  # 修订结果
    current_step: int = 0
    status: str = "initialized"  # initialized, processing, completed, error
