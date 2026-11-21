from app.ai.manager import AIManager

from app.brain.builder import BrainBuilder
from app.brain.models import BrainProfile
from app.brain.prompts import BRAIN_SYSTEM_PROMPT

from app.brain.providers.profile_provider import ProfileProvider
from app.brain.providers.memory_provider import MemoryProvider
from app.brain.providers.goal_provider import GoalProvider
from app.brain.providers.identity_provider import IdentityProvider

from app.services.brain.brain_service import BrainService


class BrainEngine:

    def __init__(self):
        self.ai = AIManager()

    async def build(
        self,
        db,
        user,
        latest_message: str = "",
    ):

        # ---------------------------------------
        # Load User Data
        # ---------------------------------------

        profile = ProfileProvider.load(
            db,
            user,
        )

        memories = MemoryProvider.load(
            db,
            user,
        )

        goals = GoalProvider.load(
            db,
            user,
        )

        identity = IdentityProvider.load(
            db,
            user,
        )

        # ---------------------------------------
        # Build Brain Prompt
        # ---------------------------------------

        prompt = BrainBuilder.build(
            profile=profile,
            memories=memories,
            goals=goals,
            identity=identity,
            latest_message=latest_message,
        )

        # ---------------------------------------
        # Generate Brain
        # ---------------------------------------

        response = await self.ai.generate_text(
            system_prompt=BRAIN_SYSTEM_PROMPT,
            user_prompt=prompt,
        )

        # ---------------------------------------
        # Validate Brain (clean markdown fences if present)
        # ---------------------------------------
        clean_response = response.strip()
        if clean_response.startswith("```"):
            clean_response = clean_response.split("\n", 1)[1] if "\n" in clean_response else clean_response
            if clean_response.endswith("```"):
                clean_response = clean_response.rsplit("```", 1)[0]
            clean_response = clean_response.strip()

        brain = BrainProfile.model_validate_json(
            clean_response
        )

        # ---------------------------------------
        # Save Brain Snapshot
        # ---------------------------------------

        BrainService.save(
            db=db,
            user=user,
            brain=brain,
        )

        # ---------------------------------------
        # Return Brain
        # ---------------------------------------

        return brain