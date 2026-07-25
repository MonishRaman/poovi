class BrainBuilder:

    @staticmethod
    def build(
        profile,
        memories,
        goals,
        identity,
        latest_message,
    ):

        return f"""
USER PROFILE

{profile}

==================

GOALS

{goals}

==================

MEMORIES

{memories}

==================

LATEST MESSAGE

{latest_message}

==================

IDENTITY

{identity}

==================

Infer long-term user characteristics.

Return ONLY JSON.
"""