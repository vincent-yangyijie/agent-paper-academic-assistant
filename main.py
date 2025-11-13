#!/usr/bin/env python3
"""
Agent Paper - AI-Powered Academic Research Assistant
基于智能学术专家方法论的5步论文写作系统
"""

import os
import asyncio
from typing import List, Dict, Any, Optional
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import uvicorn

from agents.literature_analyzer import LiteratureAnalyzerAgent
from agents.theme_miner import ThemeMinerAgent
from agents.framework_builder import FrameworkBuilderAgent
from agents.content_generator import ContentGeneratorAgent
from agents.revision_specialist import RevisionSpecialistAgent
from utils.document_processor import DocumentProcessor
from models.paper import PaperState, LiteratureSource

app = FastAPI(title="Agent Paper", description="AI学术论文写作助手")

# 全局状态管理
paper_states: Dict[str, PaperState] = {}

class PaperRequest(BaseModel):
    session_id: str
    action: str
    data: Dict[str, Any]

@app.post("/upload-literature")
async def upload_literature(files: List[UploadFile] = File(...)):
    """上传文献文件"""
    session_id = f"session_{len(paper_states)}"
    paper_state = PaperState(session_id=session_id)

    processor = DocumentProcessor()

    for file in files:
        try:
            content = await file.read()
            text_content = processor.process_file(content, file.filename)
            source = LiteratureSource(
                filename=file.filename,
                content=text_content,
                file_type=file.filename.split('.')[-1].lower()
            )
            paper_state.literature_sources.append(source)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"处理文件 {file.filename} 时出错: {str(e)}")

    paper_states[session_id] = paper_state
    return {"session_id": session_id, "message": f"成功上传 {len(files)} 个文献文件"}

@app.post("/execute-step")
async def execute_step(request: PaperRequest):
    """执行指定步骤"""
    if request.session_id not in paper_states:
        raise HTTPException(status_code=404, detail="会话不存在")

    paper_state = paper_states[request.session_id]

    try:
        if request.action == "analyze_literature":
            agent = LiteratureAnalyzerAgent()
            results = await agent.execute(paper_state.literature_sources)
            paper_state.step1_results = results

        elif request.action == "mine_themes":
            if not paper_state.step1_results:
                raise HTTPException(status_code=400, detail="请先完成文献分析步骤")
            agent = ThemeMinerAgent()
            results = await agent.execute(paper_state.step1_results)
            paper_state.step2_results = results

        elif request.action == "build_framework":
            if not paper_state.step2_results:
                raise HTTPException(status_code=400, detail="请先完成主题挖掘步骤")
            agent = FrameworkBuilderAgent()
            results = await agent.execute(paper_state.step2_results)
            paper_state.step3_results = results

        elif request.action == "generate_content":
            if not paper_state.step3_results:
                raise HTTPException(status_code=400, detail="请先完成框架构建步骤")
            agent = ContentGeneratorAgent()
            results = await agent.execute(paper_state.step3_results, request.data.get("chapter"))
            paper_state.step4_results = results

        elif request.action == "revise_content":
            if not paper_state.step4_results:
                raise HTTPException(status_code=400, detail="请先完成内容生成步骤")
            agent = RevisionSpecialistAgent()
            results = await agent.execute(paper_state.step4_results, request.data.get("content"))
            paper_state.step5_results = results

        else:
            raise HTTPException(status_code=400, detail=f"未知操作: {request.action}")

        return {"status": "success", "results": results}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"执行步骤时出错: {str(e)}")

@app.get("/paper-state/{session_id}")
async def get_paper_state(session_id: str):
    """获取论文状态"""
    if session_id not in paper_states:
        raise HTTPException(status_code=404, detail="会话不存在")

    return paper_states[session_id].dict()

@app.delete("/session/{session_id}")
async def delete_session(session_id: str):
    """删除会话"""
    if session_id in paper_states:
        del paper_states[session_id]
        return {"message": "会话已删除"}
    else:
        raise HTTPException(status_code=404, detail="会话不存在")

if __name__ == "__main__":
    # 检查Google API密钥
    import os
    if not os.getenv("GOOGLE_API_KEY"):
        print("警告: 未设置GOOGLE_API_KEY环境变量")
        print("请设置环境变量: set GOOGLE_API_KEY='your-google-api-key'")

    uvicorn.run(app, host="0.0.0.0", port=8000)
