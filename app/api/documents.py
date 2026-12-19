
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.core.config import settings
from app.rag.retriever import index_document

import shutil


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    file_extension = ""

    if file.filename:
        file_extension = "." + file.filename.split(".")[-1].lower()

    if file_extension not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are allowed."
        )

    file_path = settings.UPLOAD_DIR / file.filename

    try:

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        chunks_count = index_document(str(file_path))

        return {
            "message": "Document uploaded and indexed successfully.",
            "filename": file.filename,
            "chunks_indexed": chunks_count
        }

    except Exception as error:

        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        await file.close()
