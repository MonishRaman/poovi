from app.context.models.context_item import ContextItem


class PromptBuilder:

    def build(
        self,
        items: list[ContextItem],
        user_message: str = "",
    ) -> str:

        sections = []

        # 1. Profile Section
        profile_items = [i for i in items if i.source == "profile"]
        if profile_items:
            profile = profile_items[0].data
            profile_lines = ["## USER PROFILE"]
            if getattr(profile, "name", None):
                profile_lines.append(f"Name: {profile.name}")
            if getattr(profile, "institution", None):
                profile_lines.append(f"Institution: {profile.institution}")
            if getattr(profile, "department", None):
                profile_lines.append(f"Department: {profile.department}")
            if getattr(profile, "skills", None):
                profile_lines.append(f"Skills: {', '.join(profile.skills)}")
            if getattr(profile, "career_goal", None):
                profile_lines.append(f"Career Goal: {profile.career_goal}")
            if len(profile_lines) > 1:
                sections.append("\n".join(profile_lines))

        # 2. Conversation Section
        conv_items = [i for i in items if i.source == "conversation"]
        if conv_items:
            conv_lines = ["## RECENT CONVERSATION"]
            for item in conv_items:
                if isinstance(item.data, dict):
                    role = item.data.get("role", "user")
                    content = item.data.get("content", "")
                    conv_lines.append(f"{role.capitalize()}: {content}")
            sections.append("\n".join(conv_lines))

        # 3. Memories Section
        mem_items = [i for i in items if i.source == "memory"]
        if mem_items:
            mem_lines = ["## RELEVANT MEMORIES"]
            for item in mem_items:
                memory = item.data
                title = getattr(memory, "title", "Untitled")
                content = getattr(memory, "content", "")
                cat = getattr(memory, "category", "")
                mem_lines.append(f"- [{cat}] {title}: {content}")
            sections.append("\n".join(mem_lines))

        # 4. Knowledge Section
        know_items = [i for i in items if i.source == "knowledge"]
        if know_items:
            know_lines = ["## KNOWLEDGE"]
            for item in know_items:
                chunk = item.data
                text = getattr(chunk, "text", str(chunk))
                know_lines.append(f"Chunk: {text}")
            sections.append("\n\n".join(know_lines))

        # 5. Planner / Active Tasks Section
        planner_items = [i for i in items if i.source == "planner"]
        if planner_items:
            planner_lines = ["## ACTIVE TASKS"]
            for item in planner_items:
                task = item.data
                title = getattr(task, "title", str(task))
                planner_lines.append(f"- {title}")
            sections.append("\n".join(planner_lines))

        # 6. Brain / Identity Section
        brain_items = [i for i in items if i.source == "brain"]
        if brain_items:
            brain_lines = ["## SYSTEM BRAIN"]
            for item in brain_items:
                brain_lines.append(str(item.data))
            sections.append("\n".join(brain_lines))

        prompt = "\n\n--------------------\n\n".join(sections)

        if user_message:
            if prompt:
                prompt += "\n\n--------------------\n\n"
            prompt += f"Current User Message:\n{user_message}"

        return prompt
