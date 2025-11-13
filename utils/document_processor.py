"""
文档处理工具
支持PDF、DOCX、TXT等格式的文档解析
"""

import os
from typing import Optional, Dict, Any
from pathlib import Path
import fitz  # PyMuPDF for PDF processing
from docx import Document
import PyPDF2
import io

class DocumentProcessor:
    """文档处理器类"""

    def __init__(self):
        self.supported_formats = ['pdf', 'docx', 'txt']

    def process_file(self, file_content: bytes, filename: str) -> str:
        """
        处理上传的文件内容

        Args:
            file_content: 文件的字节内容
            filename: 文件名

        Returns:
            提取的文本内容
        """
        file_extension = self._get_file_extension(filename).lower()

        if file_extension not in self.supported_formats:
            raise ValueError(f"不支持的文件格式: {file_extension}")

        try:
            if file_extension == 'pdf':
                return self._process_pdf(file_content)
            elif file_extension == 'docx':
                return self._process_docx(file_content)
            elif file_extension == 'txt':
                return self._process_txt(file_content)
            else:
                raise ValueError(f"未知的文件格式: {file_extension}")
        except Exception as e:
            raise Exception(f"处理文件 {filename} 时出错: {str(e)}")

    def _process_pdf(self, file_content: bytes) -> str:
        """处理PDF文件"""
        try:
            # 首先尝试使用PyMuPDF
            pdf_document = fitz.open(stream=file_content, filetype="pdf")
            text = ""
            for page_num in range(len(pdf_document)):
                page = pdf_document.load_page(page_num)
                text += page.get_text()
            pdf_document.close()
            return text
        except Exception as e:
            # 如果PyMuPDF失败，尝试PyPDF2
            try:
                pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text
            except Exception as e2:
                raise Exception(f"PDF处理失败: {str(e)}, {str(e2)}")

    def _process_docx(self, file_content: bytes) -> str:
        """处理DOCX文件"""
        try:
            doc = Document(io.BytesIO(file_content))
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            raise Exception(f"DOCX处理失败: {str(e)}")

    def _process_txt(self, file_content: bytes) -> str:
        """处理TXT文件"""
        try:
            return file_content.decode('utf-8')
        except UnicodeDecodeError:
            # 尝试其他编码
            try:
                return file_content.decode('gbk')
            except UnicodeDecodeError:
                return file_content.decode('latin-1')

    def _get_file_extension(self, filename: str) -> str:
        """获取文件扩展名"""
        return Path(filename).suffix[1:]  # 移除前面的点

    def extract_metadata(self, text: str) -> Dict[str, Any]:
        """
        从文本中提取元数据
        包括标题、作者、年份等信息
        """
        metadata = {
            'title': None,
            'authors': [],
            'year': None,
            'abstract': None,
            'keywords': []
        }

        lines = text.split('\n')
        lines = [line.strip() for line in lines if line.strip()]

        # 简单的启发式提取
        for i, line in enumerate(lines[:20]):  # 只检查前20行
            # 查找标题（通常是第一行或第二行）
            if not metadata['title'] and len(line) > 10 and len(line) < 200:
                metadata['title'] = line
                continue

            # 查找作者（通常包含人名模式）
            if not metadata['authors'] and (' and ' in line.lower() or ',' in line):
                # 简单的作者提取逻辑
                if len(line.split()) > 2:
                    metadata['authors'] = [line]
                continue

            # 查找年份
            if not metadata['year']:
                import re
                year_match = re.search(r'\b(19|20)\d{2}\b', line)
                if year_match:
                    metadata['year'] = int(year_match.group())
                    continue

        return metadata
