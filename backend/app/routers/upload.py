from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import os
import shutil
import zipfile
from datetime import datetime
from app.config import settings
from app.utils.file_handler import save_uploaded_file, extract_zip_if_needed

router = APIRouter()

@router.post("/upload")
async def upload_code(file: UploadFile = File(...)):
    """Upload legacy code file or zip"""
    try:
        # Validate file type
        allowed_extensions = ['.py', '.js', '.java', '.zip', '.txt']
        file_ext = os.path.splitext(file.filename)[1].lower()
        
        if file_ext not in allowed_extensions:
            raise HTTPException(status_code=400, detail=f"File type {file_ext} not allowed")
        
        # Save file
        file_path = await save_uploaded_file(file, settings.UPLOAD_DIR)
        
        # Extract if zip
        extracted_path = None
        if file_ext == '.zip':
            extracted_path = extract_zip_if_needed(file_path, f"{settings.UPLOAD_DIR}/extracted")
        
        return JSONResponse({
            "status": "success",
            "filename": file.filename,
            "file_path": file_path,
            "extracted_path": extracted_path,
            "message": "File uploaded successfully"
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/upload/list")
async def list_uploaded_files():
    """List all uploaded files"""
    try:
        files = []
        for f in os.listdir(settings.UPLOAD_DIR):
            if os.path.isfile(os.path.join(settings.UPLOAD_DIR, f)):
                files.append({
                    "name": f,
                    "size": os.path.getsize(os.path.join(settings.UPLOAD_DIR, f)),
                    "modified": datetime.fromtimestamp(
                        os.path.getmtime(os.path.join(settings.UPLOAD_DIR, f))
                    ).isoformat()
                })
        return {"files": files}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))