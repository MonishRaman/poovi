from app.context.models.context_item import ContextItem


class ContextRanker:

    MAX_ITEMS = 25

    def rank(
        self,
        items: list[ContextItem],
    ) -> list[ContextItem]:

        ranked = sorted(
            items,
            key=lambda x: (getattr(x, "priority", 0), getattr(x, "score", 0.0)),
            reverse=True,
        )

        return ranked[: self.MAX_ITEMS]