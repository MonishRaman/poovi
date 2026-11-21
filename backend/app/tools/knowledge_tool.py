from app.tools.base import BaseTool
from app.tools.result import ToolResult
from app.services.knowledge.knowledge_service import KnowledgeService


class KnowledgeTool(BaseTool):

    @property
    def name(self) -> str:
        return "knowledge"

    @property
    def description(self) -> str:
        return (
            "Searches the user's uploaded documents and "
            "retrieves relevant knowledge using semantic search."
        )

    async def can_handle(
        self,
        message: str,
        context=None,
    ) -> bool:

        message_lower = message.lower()

        knowledge_keywords = [
            "according to my documents",
            "according to my document",
            "according to my notes",
            "according to the document",
            "according to the pdf",
            "according to the pdf",
            "in my documents",
            "in my document",
            "in my notes",
            "from my documents",
            "from my document",
            "from my notes",
            "from the pdf",
            "from the pdf",
            "what does my document say",
            "what does my pdf say",
            "what do my notes say",
            "search my documents",
            "search my notes",
            "search my files",
            "search my pdf",
            "find in my documents",
            "find in my notes",
            "uploaded document",
            "uploaded documents",
            "uploaded pdf",
            "uploaded pdfs",
            "my uploaded files",
            "my uploaded documents",
        ]

        return any(
            keyword in message_lower
            for keyword in knowledge_keywords
        )

    async def execute(
        self,
        db,
        user,
        message: str,
        context=None,
    ) -> ToolResult:

        if user is None:

            return ToolResult(
                success=False,
                tool_name=self.name,
                message="User information is unavailable.",
            )

        if db is None:

            return ToolResult(
                success=False,
                tool_name=self.name,
                message="Database session is unavailable.",
            )

        try:

            chunks = await KnowledgeService.get_relevant_chunks(
                db=db,
                user=user,
                message=message,
                limit=5,
            )

            if not chunks:

                return ToolResult(
                    success=True,
                    tool_name=self.name,
                    data=[],
                    message=(
                        "No relevant information was found "
                        "in the user's uploaded documents."
                    ),
                    should_continue=True,
                )

            results = []

            for chunk in chunks:
                if isinstance(chunk, dict):
                    results.append(
                        {
                            "id": str(chunk.get("id", "")),
                            "document_id": str(chunk.get("document_id", "")),
                            "filename": chunk.get("filename", "Document"),
                            "chunk_index": chunk.get("chunk_index"),
                            "text": chunk.get("text", ""),
                            "similarity": chunk.get("similarity", 1.0),
                        }
                    )
                else:
                    results.append(
                        {
                            "id": str(getattr(chunk, "id", "")),
                            "document_id": str(getattr(chunk, "document_id", "")),
                            "filename": getattr(chunk, "filename", "Document"),
                            "chunk_index": getattr(chunk, "chunk_index", None),
                            "text": getattr(chunk, "text", ""),
                            "similarity": getattr(chunk, "similarity", 1.0),
                        }
                    )

            return ToolResult(
                success=True,
                tool_name=self.name,
                data=results,
                message=(
                    f"Retrieved {len(results)} "
                    "relevant knowledge chunks."
                ),
                should_continue=True,
            )

        except Exception as exc:

            return ToolResult(
                success=False,
                tool_name=self.name,
                message=(
                    f"Knowledge search failed: {str(exc)}"
                ),
                should_continue=False,
            )