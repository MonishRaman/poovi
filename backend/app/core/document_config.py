from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DOCUMENT_STORAGE = BASE_DIR / "storage" / "documents"

MAX_DOCUMENT_SIZE = 25 * 1024 * 1024

SUPPORTED_DOCUMENT_TYPES = [
    ".pdf",
    ".docx",
    ".pptx",
    ".txt",
    ".md",
]
