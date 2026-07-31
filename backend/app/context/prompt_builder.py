from app.context.models.context_item import ContextItem


class PromptBuilder:

    def build(
        self,
        items: list[ContextItem],
    ) -> str:

        prompt = ""

        for item in items:

            if item.source == "profile":
                profile = item.data
                prompt += "## User Profile\n"

                if getattr(profile, "name", None):
                    prompt += f"Name: {profile.name}\n"

                if getattr(profile, "institution", None):
                    prompt += f"Institution: {profile.institution}\n"

                if getattr(profile, "department", None):
                    prompt += f"Department: {profile.department}\n"

                if getattr(profile, "skills", None):
                    prompt += f"Skills: {', '.join(profile.skills)}\n"

                if getattr(profile, "career_goal", None):
                    prompt += f"Career Goal: {profile.career_goal}\n"

                prompt += "\n"

            elif item.source == "conversation":
                if isinstance(item.data, dict):
                    role = item.data.get("role", "user")
                    content = item.data.get("content", "")
                    prompt += f"{role}: {content}\n"

            elif item.source == "memory":
                memory = item.data
                prompt += "## Relevant Memory\n"
                prompt += f"Title: {getattr(memory, 'title', '')}\n"
                prompt += f"Content: {getattr(memory, 'content', '')}\n"
                prompt += f"Category: {getattr(memory, 'category', '')}\n\n"

            elif item.source == "knowledge":
                chunk = item.data
                prompt += "## Knowledge Base\n"
                text = getattr(chunk, "text", str(chunk))
                prompt += f"{text}\n\n"

        return prompt
