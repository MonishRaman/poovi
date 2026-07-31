from uuid import UUID
from app.repositories.conversation_repository import ConversationRepository


class ConversationService:

    @staticmethod
    def create_conversation(db, user, title: str | None = "New Chat"):
        return ConversationRepository.create(
            db=db,
            user_id=user.id,
            title=title,
        )

    @staticmethod
    def get_by_id(db, conversation_id, user_id=None):
        return ConversationRepository.get_by_id(
            db=db,
            conversation_id=conversation_id,
            user_id=user_id,
        )

    @staticmethod
    def get_user_conversations(db, user_id):
        return ConversationRepository.get_all_by_user(
            db=db,
            user_id=user_id,
        )

    @staticmethod
    def rename_conversation(db, conversation_id, user_id, title: str):
        return ConversationRepository.rename(
            db=db,
            conversation_id=conversation_id,
            user_id=user_id,
            title=title,
        )

    @staticmethod
    def delete_conversation(db, conversation_id, user_id):
        return ConversationRepository.delete(
            db=db,
            conversation_id=conversation_id,
            user_id=user_id,
        )

    @staticmethod
    def validate_user_access(db, conversation_id, user_id) -> bool:
        conv = ConversationRepository.get_by_id(
            db=db,
            conversation_id=conversation_id,
            user_id=user_id,
        )
        return conv is not None

    @staticmethod
    def add_message(db, conversation_id, role: str, content: str):
        return ConversationRepository.add_message(
            db=db,
            conversation_id=conversation_id,
            role=role,
            content=content,
        )
