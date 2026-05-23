from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from typing import Optional
import sys
import os
import shutil
import tempfile

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from scripts.ingest_repo import ingest_repository, ingest_zip
from services.retriever import clear_collection

router = APIRouter()

@router.post("/ingest")
async def ingest_endpoint(
    repo_url: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None)
):
    try:
        if not repo_url and not file:
            raise HTTPException(status_code=400, detail="Must provide either a GitHub URL or upload a ZIP file.")
            
        # Clear the old vector database completely before ingesting the new one
        clear_collection()
        
        if file:
            if not file.filename.endswith('.zip'):
                raise HTTPException(status_code=400, detail="Only .zip files are supported.")
                
            temp_zip_path = tempfile.mktemp(suffix=".zip")
            with open(temp_zip_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
                
            try:
                result = ingest_zip(temp_zip_path)
            finally:
                if os.path.exists(temp_zip_path):
                    os.remove(temp_zip_path)
            return result
        else:
            # Run the URL ingestion script
            result = ingest_repository(repo_url)
            return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ingestion failed: {str(e)}")
