from pathlib import Path

from app.engines.knowledge.extractors.pdf_extractor import PDFExtractor
from app.engines.knowledge.extractors.docx_extractor import DOCXExtractor
from app.engines.knowledge.extractors.text_extractor import TextExtractor


class ExtractorFactory:

    @staticmethod
    def extract(path):

        ext = Path(path).suffix.lower()

        if ext == ".pdf":
            return PDFExtractor.extract(path)

        if ext == ".docx":
            return DOCXExtractor.extract(path)

        if ext in [".txt", ".md"]:
            return TextExtractor.extract(path)

        raise ValueError("Unsupported document.")