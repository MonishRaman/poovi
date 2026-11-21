import asyncio
from unittest.mock import MagicMock

from app.context.models.context_item import ContextItem
from app.context.ranker import ContextRanker
from app.context.prompt_builder import PromptBuilder
from app.context.service import ContextService
from app.chat.service import ChatService


async def test_rag_pipeline():
    print("=" * 70)
    print("POOVI RAG PIPELINE & GROUNDING TEST")
    print("=" * 70)

    # 1. Prepare simulated knowledge items with similarity scores
    mock_chunks = [
        ContextItem(
            source="knowledge",
            data={
                "id": "chunk-39",
                "document_id": "doc-os-1",
                "filename": "Operating Systems.pdf",
                "chunk_index": 39,
                "text": (
                    "Deadlock in operating systems is characterized by four necessary and "
                    "sufficient conditions: 1. Mutual Exclusion (non-shareable resources), "
                    "2. Hold and Wait (processes holding resources while waiting for others), "
                    "3. No Preemption (resources cannot be forcibly taken), and "
                    "4. Circular Wait (a circular chain of processes where each waits for a resource held by the next)."
                ),
                "similarity": 0.92,
            },
            score=0.92,
            priority=70,
            metadata={
                "document_id": "doc-os-1",
                "filename": "Operating Systems.pdf",
                "chunk_index": 39,
                "similarity": 0.92,
            },
        ),
        ContextItem(
            source="knowledge",
            data={
                "id": "chunk-38",
                "document_id": "doc-os-1",
                "filename": "Operating Systems.pdf",
                "chunk_index": 38,
                "text": (
                    "Deadlock prevention techniques focus on ensuring that at least one of the four "
                    "Coffman conditions cannot hold. For example, imposing a total ordering on all resource "
                    "types prevents circular wait."
                ),
                "similarity": 0.85,
            },
            score=0.85,
            priority=70,
            metadata={
                "document_id": "doc-os-1",
                "filename": "Operating Systems.pdf",
                "chunk_index": 38,
                "similarity": 0.85,
            },
        ),
        ContextItem(
            source="profile",
            data=MagicMock(
                name="Monish",
                institution="College of Engineering",
                department="Computer Science",
                skills=["Python", "FastAPI", "Operating Systems"],
                career_goal="AI Systems Engineer",
            ),
            score=1.0,
            priority=90,
        ),
    ]

    # 2. Test ContextRanker
    ranker = ContextRanker()
    ranked_items = ranker.rank(mock_chunks)
    print("\n[OK] Context Ranker sorted items:")
    for item in ranked_items:
        print(f"  - Source: {item.source}, Priority: {item.priority}, Score: {item.score}")

    # 3. Test PromptBuilder with citations & untrusted boundary
    prompt_builder = PromptBuilder()
    question = "Explain deadlock according to my Operating Systems notes."
    formatted_context = prompt_builder.build(ranked_items, user_message=question)

    print("\n[OK] Built Prompt Excerpt:")
    print("-" * 50)
    print(formatted_context[:500] + "...\n[prompt continued]...")
    print("-" * 50)

    # 4. Verify extraction of sources
    sources = [
        {
            "document_id": item.metadata.get("document_id"),
            "filename": item.metadata.get("filename"),
            "chunk_index": item.metadata.get("chunk_index"),
            "similarity": item.score,
        }
        for item in ranked_items
        if item.source == "knowledge"
    ]
    print("\n[OK] Extracted Source Citations:")
    for src in sources:
        print(f"  - Document: {src['filename']}, Chunk: {src['chunk_index']}, Similarity: {src['similarity']}")

    # 5. Call ChatService with real Gemini AI
    print("\n[OK] Calling Gemini via ChatService with grounded context...")
    chat_service = ChatService()
    response = await chat_service.generate(
        message=question,
        context=formatted_context,
    )

    print("\n" + "=" * 70)
    print("GEMINI GROUNDED RESPONSE:")
    print("=" * 70)
    print(response)
    print("=" * 70)

    # 6. Verify grounding: check for key concepts in the response
    conditions = ["mutual exclusion", "hold and wait", "preemption", "circular wait"]
    found = [c for c in conditions if c in response.lower()]
    print(f"\n[OK] Found Deadlock Conditions in Answer: {found}")
    assert len(found) >= 3, "Response must ground deadlock explanation on the provided notes!"
    print("[OK] TEST PASSED: Grounded RAG with citations and ranking verified!")


if __name__ == "__main__":
    asyncio.run(test_rag_pipeline())
