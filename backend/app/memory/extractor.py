# from app.ai.manager import AIManager
# from app.ai.models.memory_extraction import MemoryExtraction
# from app.ai.prompts.memory_extraction import MEMORY_EXTRACTION_PROMPT


# class MemoryExtractor:

#     def __init__(self):

#         self.ai = AIManager()

#     async def extract(

#         self,

#         message,

#         response,

#     ):

#         prompt = f"""

# User Message:

# {message}

# Assistant Response:

# {response}

# """

#         result = await self.ai.generate_json(

#             system_prompt=MEMORY_EXTRACTION_PROMPT,

#             user_prompt=prompt,

#         )

#         # Default values
#         result.setdefault("remember", False)
#         result.setdefault("category", "Other")
#         result.setdefault("title", "")
#         result.setdefault("content", "")
#         result.setdefault("importance_level", "medium")
#         result.setdefault("importance_score", 5)

#         # Clean values
#         result["importance_level"] = (
#             str(result["importance_level"])
#             .strip()
#             .lower()
#         )

#         if result["importance_level"] not in ["low", "medium", "high"]:
#             result["importance_level"] = "medium"

#         try:
#             result["importance_score"] = int(result["importance_score"])
#         except:
#             result["importance_score"] = 5

#         print("\n========== MEMORY EXTRACTION ==========")
#         print(result)
#         print("=======================================\n")

#         return MemoryExtraction(**result)