class ContextBuilder:

    @staticmethod
    def build(memories):

        if not memories:
            return ""

        sections = []

        for memory in memories[:8]:

            sections.append(
                f"""
Title: {memory.title}
Category: {memory.category}
Importance: {memory.importance_level}
Content: {memory.content}
"""
            )

        return "\n".join(sections)