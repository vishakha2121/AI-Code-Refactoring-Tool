from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import os

from app.services.ast_parser import ASTParser
from app.services.gemini_refactor_mock import GeminiRefactor
from app.services.code_embeddings import CodeEmbeddings
from app.models.refactoring_job import RefactoringJob
from app.config import settings
from app.utils.file_handler import read_file_content, save_refactored_code

router = APIRouter()

class RefactorRequest(BaseModel):
    file_path: str
    architecture_type: str = "clean"
    job_id: Optional[int] = None

@router.post("/refactor")
async def refactor_code(request: RefactorRequest, background_tasks: BackgroundTasks):
    """Refactor legacy code to modern architecture"""
    try:
        # Read file content
        code_content = read_file_content(request.file_path)
        
        # Parse AST
        ast_parser = ASTParser()
        ast_tree = ast_parser.parse(code_content, language="python")
        
        # Generate embeddings
        embedder = CodeEmbeddings()
        embedding = embedder.generate_embedding(code_content)
        
        # Call Gemini for refactoring
        refactor_engine = GeminiRefactor()
        refactored_code = await refactor_engine.refactor(
            original_code=code_content,
            architecture=request.architecture_type,
            ast_info=ast_tree
        )
        
        # Save result
        output_path = save_refactored_code(refactored_code, request.file_path, settings.OUTPUT_DIR)
        
        # Create job record (in real app, save to DB)
        job = {
            "id": request.job_id or 1,
            "original_code": code_content,
            "refactored_code": refactored_code,
            "output_path": output_path
        }
        
        return JSONResponse({
            "status": "success",
            "job_id": job["id"],
            "original_code": code_content[:500] + "...",  # Preview
            "refactored_code": refactored_code[:500] + "...",
            "full_output_path": output_path,
            "ast_summary": {"nodes": len(ast_tree) if isinstance(ast_tree, list) else 1},
            "embedding_dim": len(embedding)
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Refactoring failed: {str(e)}")

@router.get("/refactor/{job_id}/download")
async def download_refactored_code(job_id: int):
    """Download full refactored code"""
    output_path = f"{settings.OUTPUT_DIR}/refactored_code/job_{job_id}.py"
    if not os.path.exists(output_path):
        raise HTTPException(status_code=404, detail="Refactored code not found")
    
    from fastapi.responses import FileResponse
    return FileResponse(output_path, filename=f"refactored_job_{job_id}.py")