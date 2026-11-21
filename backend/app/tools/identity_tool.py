from app.tools.base import BaseTool
from app.tools.result import ToolResult


class IdentityTool(BaseTool):

    @property
    def name(self) -> str:
        return "identity"

    @property
    def description(self) -> str:
        return (
            "Retrieves information about the current user, "
            "including their name, username, email, and "
            "known identity traits."
        )

    async def can_handle(
        self,
        message: str,
        context=None,
    ) -> bool:

        message_lower = message.lower()

        identity_keywords = [
            "who am i",
            "what is my name",
            "what's my name",
            "my name",
            "my username",
            "what is my username",
            "what's my username",
            "my email",
            "what is my email",
            "what's my email",
            "about me",
            "what do you know about me",
        ]

        return any(
            keyword in message_lower
            for keyword in identity_keywords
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

        data = {
            "name": getattr(
                user,
                "name",
                None,
            ),
            "username": getattr(
                user,
                "username",
                None,
            ),
            "email": getattr(
                user,
                "email",
                None,
            ),
        }

        identity_traits = getattr(
            user,
            "identity_traits",
            [],
        )

        traits = []

        for trait in identity_traits:

            traits.append(
                {
                    "trait": getattr(
                        trait,
                        "trait",
                        None,
                    ),
                    "value": getattr(
                        trait,
                        "value",
                        None,
                    ),
                }
            )

        data["identity_traits"] = traits

        return ToolResult(
            success=True,
            tool_name=self.name,
            data=data,
            message="User identity information retrieved successfully.",
            should_continue=True,
        )