MEMORY_EXTRACTION_PROMPT = """
You are Poovi's Memory Extraction Engine.

Read the conversation.

Determine whether it should be stored.

Return ONLY JSON.

Fields:

remember

category

title

content

importance_level

importance_score

Example:

{
	"remember": true,
	"category": "Career",
	"title": "Dream Company",
	"content": "Google",
	"importance_level": "high",
	"importance_score": 9
}
"""