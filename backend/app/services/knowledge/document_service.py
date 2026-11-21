import hashlib
import os
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.core.config import settings
from app.repositories.document_repository import DocumentRepository


class DocumentService:

    @staticmethod
    async def save(upload: UploadFile, db: Session = None, user_id=None):
        if not upload.filename:
            raise ValueError("Filename cannot be empty.")

        extension = Path(upload.filename).suffix.lower()

        if extension not in settings.SUPPORTED_DOCUMENT_TYPES:
            raise ValueError(f"Unsupported file type '{extension}'. Allowed: {', '.join(settings.SUPPORTED_DOCUMENT_TYPES)}")

        # Read file into memory or chunks to inspect size & magic bytes
        contents = await upload.read()
        file_size = len(contents)

        if file_size == 0:
            raise ValueError("Uploaded file is empty.")

        if file_size > settings.MAX_DOCUMENT_SIZE:
            raise ValueError(
                f"File exceeds maximum allowed size of {settings.MAX_DOCUMENT_SIZE // (1024 * 1024)}MB."
            )

        # Check user quota if DB session and user_id are supplied
        if db is not None and user_id is not None:
            current_storage = DocumentRepository.storage_used(db, user_id)
            if current_storage + file_size > settings.USER_STORAGE_QUOTA_BYTES:
                raise ValueError(
                    f"Storage quota exceeded. Your current usage is {current_storage // (1024 * 1024)}MB "
                    f"and maximum quota is {settings.USER_STORAGE_QUOTA_BYTES // (1024 * 1024)}MB."
                )

        # Magic bytes / file structure validation
        if extension == ".pdf":
            if not contents.startswith(b"%PDF"):
                raise ValueError("Corrupt or invalid PDF file header (magic bytes check failed).")
        elif extension in {".txt", ".md"}:
            try:
                decoded = contents.decode("utf-8")
                if "\x00" in decoded:
                    raise ValueError("Binary / null bytes detected in plain text document.")
            except UnicodeDecodeError:
                raise ValueError("Text document must be valid UTF-8 encoded text.")

        # Compute SHA-256 hash
        content_hash = hashlib.sha256(contents).hexdigest()

        # Save to disk
        filename = f"{uuid4()}{extension}"
        filepath = settings.DOCUMENT_STORAGE / filename

        settings.DOCUMENT_STORAGE.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(filepath, "wb") as f:
            f.write(contents)

        return {
            "filename": upload.filename,
            "stored_filename": filename,
            "filepath": filepath,
            "file_type": extension,
            "extension": extension,
            "size": file_size,
            "content_hash": content_hash,
        }
