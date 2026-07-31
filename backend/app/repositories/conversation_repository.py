from app.models.conversation import ConversationMessage


class ConversationRepository:

    @staticmethod
    def get_recent_messages(
        db,
        conversation_id,
        limit=10,
    ):
        if not db or not conversation_id:
            return []

        try:
            messages = (
                db.query(ConversationMessage)
                .filter(ConversationMessage.conversation_id == conversation_id)
                .order_by(ConversationMessage.created_at.desc())
                .limit(limit)
                .all()
            )
            return messages[::-1]
        except Exception:
            return []
