import os
import shutil
import zipfile
from pathlib import Path
from fastapi import UploadFile
import aiofiles

async def save_uploaded_file(file: UploadFile, upload_dir: str) -> str:
    """Save uploaded file to disk"""
    os.makedirs(upload_dir, exist_ok=True)
    
    file_path = os.path.join(upload_dir, file.filename)
    
    async with aiofiles.open(file_path, 'wb') as out_file:
        content = await file.read()
        await out_file.write(content)
    
    return file_path

def extract_zip_if_needed(zip_path: str, extract_to: str) -> str:
    """Extract zip file if needed"""
    if not zip_path.endswith('.zip'):
        return None
    
    os.makedirs(extract_to, exist_ok=True)
    
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    
    return extract_to

def read_file_content(file_path: str) -> str:
    """Read content of a file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def save_refactored_code(code: str, original_path: str, output_dir: str) -> str:
    """Save refactored code to output directory"""
    os.makedirs(f"{output_dir}/refactored_code", exist_ok=True)
    
    original_name = Path(original_path).stem
    output_path = f"{output_dir}/refactored_code/{original_name}_refactored.py"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(code)
    
    return output_path

def save_test_file(test_code: str, job_id: int, output_dir: str) -> str:
    """Save generated test file"""
    os.makedirs(f"{output_dir}/test_files", exist_ok=True)
    
    output_path = f"{output_dir}/test_files/test_job_{job_id}.py"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(test_code)
    
    return output_path