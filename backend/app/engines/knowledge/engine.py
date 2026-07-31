from app.engines.knowledge.extractor import ExtractorFactory
from app.engines.knowledge.chunker import Chunker
from app.engines.knowledge.embedding import EmbeddingEngine
from app.engines.knowledge.search import SemanticSearchEngine


class KnowledgeEngine:

    def __init__(self):
        self.chunker = Chunker()
        self.embedding = EmbeddingEngine()
        self.search = SemanticSearchEngine()

    async def process_document(
        self,
        path,
    ):

        # Step 1 - Extract text
        text = ExtractorFactory.extract(path)

        # Step 2 - Split into chunks
        chunks = self.chunker.chunk(text)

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