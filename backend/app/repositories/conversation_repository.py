from app.models.conversation import Conversation, ConversationMessage


class ConversationRepository:

    @staticmethod
    def create(db, user_id, title: str | None = None):
        try:
            conversation = Conversation(
                user_id=user_id,
                title=title or "New Chat",
            )
            db.add(conversation)
            db.commit()
            db.refresh(conversation)
            return conversation
        except Exception as e:
            db.rollback()
            print("CREATE CONVERSATION ERROR:", repr(e))
            raise

    @staticmethod
    def get_all_by_user(db, user_id):
        try:
            return (
                db.query(Conversation)
                .filter(Conversation.user_id == user_id)
                .order_by(Conversation.created_at.desc())
                .all()
            )
        except Exception as e:
            db.rollback()
            print("GET USER CONVERSATIONS ERROR:", repr(e))
            return []

    @staticmethod
    def get_by_id(db, conversation_id, user_id=None):
        try:
            query = db.query(Conversation).filter(Conversation.id == conversation_id)
            if user_id is not None:
                query = query.filter(Conversation.user_id == user_id)
            return query.first()
        except Exception as e:
            db.rollback()
            print("GET CONVERSATION BY ID ERROR:", repr(e))
            return None

    @staticmethod
    def rename(db, conversation_id, user_id, title: str):
        try:
            conv = (
                db.query(Conversation)
                .filter(
                    Conversation.id == conversation_id,
                    Conversation.user_id == user_id,
                )
                .first()
            )
            if conv:
                conv.title = title
                db.commit()
                db.refresh(conv)
                return conv
            return None
        except Exception as e:
            db.rollback()
            print("RENAME CONVERSATION ERROR:", repr(e))
            raise

    @staticmethod
    def delete(db, conversation_id, user_id=None):
        try:
            query = db.query(Conversation).filter(Conversation.id == conversation_id)
            if user_id is not None:
                query = query.filter(Conversation.user_id == user_id)
            conv = query.first()
            if conv:
                db.delete(conv)
                db.commit()
                return True
            return False
        except Exception as e:
            db.rollback()
            print("DELETE CONVERSATION ERROR:", repr(e))
            raise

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
        except Exception as e:
            db.rollback()
            print("GET RECENT MESSAGES ERROR:", repr(e))
            return []

    @staticmethod
    def add_message(db, conversation_id, role: str, content: str):
        try:
            msg = ConversationMessage(
                conversation_id=conversation_id,
                role=role,
                content=content,
            )
            db.add(msg)
            db.commit()
            db.refresh(msg)
            return msg
        except Exception as e:
            db.rollback()
            print("ADD MESSAGE ERROR:", repr(e))
            raise
