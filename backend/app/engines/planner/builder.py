class PlannerBuilder:

    @staticmethod
    def build(
        brain,
        goal,
    ):

        return f"""
USER BRAIN

{brain}

=========================

GOAL

{goal}

=========================

Generate:

1. Vision

2. Strategy

3. Milestones

4. Tasks

Return ONLY JSON.
"""