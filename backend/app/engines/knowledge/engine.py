from app.engines.knowledge.extractor import ExtractorFactory
from app.engines.knowledge.chunker import Chunker
from app.engines.knowledge.embedding import EmbeddingEngine


class KnowledgeEngine:

    def __init__(self):
        self.embedding = EmbeddingEngine()

    async def process_document(
        self,
        path,
    ):

        # Step 1 - Extract text
        text = ExtractorFactory.extract(path)

        # Step 2 - Split into chunks
        chunks = Chunker.chunk(text)

        # Step 3 - Generate embeddings for every chunk
        for chunk in chunks:
            chunk["embedding"] = await self.embedding.generate_embedding(
                chunk["text"]
            )

        return {
            "text": text,
            "document": {
                "characters": len(text),
                "words": len(text.split()),
                "chunks": len(chunks),
            },
            "chunks": chunks,
        }