from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional

from app.services.test_generator_mock import TestGenerator
from app.config import settings

router = APIRouter()

class TestRequest(BaseModel):
    code: str
    framework: str = "pytest"
    job_id: Optional[int] = None

@router.post("/generate-tests")
async def generate_tests(request: TestRequest):
    """Generate test cases for refactored code"""
    try:
        test_gen = TestGenerator()
        test_cases = await test_gen.generate_tests(
            code=request.code,
            framework=request.framework
        )
        
        # Save test file
        test_file_path = f"{settings.OUTPUT_DIR}/test_files/test_job_{request.job_id or 'temp'}.py"
        with open(test_file_path, 'w') as f:
            f.write(test_cases)
        
        return JSONResponse({
            "status": "success",
            "test_code": test_cases,
            "test_file_path": test_file_path,
            "framework": request.framework,
            "test_count": test_cases.count("def test_")
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Test generation failed: {str(e)}")

@router.get("/tests/{job_id}/download")
async def download_tests(job_id: int):
    """Download generated test file"""
    test_path = f"{settings.OUTPUT_DIR}/test_files/test_job_{job_id}.py"
    if not os.path.exists(test_path):
        raise HTTPException(status_code=404, detail="Test file not found")
    
    from fastapi.responses import FileResponse
    return FileResponse(test_path, filename=f"test_job_{job_id}.py")