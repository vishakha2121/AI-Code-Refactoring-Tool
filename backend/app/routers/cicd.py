from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel
from typing import Optional

from app.services.cicd_generator import CICDGenerator
from app.config import settings

router = APIRouter()

class CICDRequest(BaseModel):
    platform: str = "github_actions"
    language: str = "python"
    test_command: str = "pytest"
    job_id: Optional[int] = None

@router.post("/generate-cicd")
async def generate_cicd_pipeline(request: CICDRequest):
    """Generate CI/CD pipeline configuration"""
    try:
        generator = CICDGenerator()
        pipeline_config = generator.generate_pipeline(
            platform=request.platform,
            language=request.language,
            test_command=request.test_command
        )
        
        # Save config
        if request.platform == "github_actions":
            filename = f"github_actions_job_{request.job_id or 'temp'}.yml"
        else:
            filename = f"jenkins_job_{request.job_id or 'temp'}.groovy"
        
        output_path = f"{settings.OUTPUT_DIR}/reports/{filename}"
        with open(output_path, 'w') as f:
            f.write(pipeline_config)
        
        return JSONResponse({
            "status": "success",
            "platform": request.platform,
            "config": pipeline_config,
            "download_url": f"/api/cicd/download/{filename}"
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"CI/CD generation failed: {str(e)}")

@router.get("/cicd/download/{filename}")
async def download_cicd_config(filename: str):
    """Download generated CI/CD config"""
    file_path = f"{settings.OUTPUT_DIR}/reports/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Config file not found")
    
    return FileResponse(file_path, filename=filename)