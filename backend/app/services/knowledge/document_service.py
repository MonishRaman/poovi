import shutil
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import (
    DOCUMENT_STORAGE,
    SUPPORTED_DOCUMENT_TYPES,
)


class DocumentService:

    @staticmethod
    async def save(upload: UploadFile):

        extension = Path(upload.filename).suffix.lower()

        if extension not in SUPPORTED_DOCUMENT_TYPES:
            raise ValueError("Unsupported file type.")

        filename = f"{uuid4()}{extension}"

        filepath = DOCUMENT_STORAGE / filename

        DOCUMENT_STORAGE.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(upload.file, buffer)

        return {
            "filename": upload.filename,
            "stored_filename": filename,
            "filepath": filepath,
            "file_type": extension,
            "extension": extension,
            "size": filepath.stat().st_size,
        }