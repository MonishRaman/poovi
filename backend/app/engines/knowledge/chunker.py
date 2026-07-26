import re


class Chunker:
    """
    Intelligent document chunker.

    Features:
    - Cleans extracted text
    - Splits on paragraph boundaries
    - Returns rich metadata
    - Ready for embeddings
    """

    CHUNK_SIZE = 1000
    OVERLAP = 200

    @staticmethod
    def clean(text: str) -> str:
        """Clean extracted document text."""

        if not text:
            return ""

        # Normalize line endings
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        # Remove multiple spaces/tabs
        text = re.sub(r"[ \t]+", " ", text)

        # Remove excessive blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()

    @classmethod
    def chunk(cls, text: str) -> list[dict]:
        """
        Split document into intelligent chunks.

        Returns:
            [
                {
                    "index": 0,
                    "text": "...",
                    "characters": 987,
                    "words": 165,
                }
            ]
        """

        text = cls.clean(text)

        if not text:
            return []

        paragraphs = text.split("\n\n")

        raw_chunks = []
        current = ""

        for paragraph in paragraphs:

            paragraph = paragraph.strip()

            if not paragraph:
                continue

            # If paragraph itself is too large, split it
            if len(paragraph) > cls.CHUNK_SIZE:

                if current:
                    raw_chunks.append(current.strip())
                    current = ""

                start = 0

                while start < len(paragraph):

                    end = start + cls.CHUNK_SIZE

                    raw_chunks.append(
                        paragraph[start:end].strip()
                    )

                    start += cls.CHUNK_SIZE - cls.OVERLAP

                continue

            # Normal paragraph accumulation
            if len(current) + len(paragraph) + 2 <= cls.CHUNK_SIZE:

                current += paragraph + "\n\n"

            else:

                raw_chunks.append(current.strip())

                current = paragraph + "\n\n"

        if current.strip():
            raw_chunks.append(current.strip())

        # Build metadata
        results = []

        for index, chunk in enumerate(raw_chunks):

            results.append(
                {
                    "index": index,
                    "text": chunk,
                    "characters": len(chunk),
                    "words": len(chunk.split()),
                }
            )

        return results