import os
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.core.logger import logger
from app.models.user import User
from app.models.user_profile import UserProfile
from app.models.user_identity import UserIdentity
from app.models.memory import Memory
from app.models.goal import Goal
from app.models.goal_plan import GoalPlan
from app.models.milestone import Milestone
from app.models.task import Task
from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.models.conversation import Conversation, ConversationMessage
from app.models.brain_snapshot import BrainSnapshot
from app.core.config import settings


class UserService:

    @staticmethod
    def export_user_data(db: Session, user: User) -> dict:
        """
        Exports all personal user data in accordance with privacy data portability requirements.
        """
        # User profile
        profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
        identity_traits = db.query(UserIdentity).filter(UserIdentity.user_id == user.id).all()

        # Conversations
        conversations = db.query(Conversation).filter(Conversation.user_id == user.id).all()
        conv_list = []
        for c in conversations:
            messages = (
                db.query(ConversationMessage)
                .filter(ConversationMessage.conversation_id == c.id)
                .order_by(ConversationMessage.created_at)
                .all()
            )
            conv_list.append({
                "id": str(c.id),
                "title": c.title,
                "created_at": str(c.created_at),
                "messages": [
                    {
                        "id": str(m.id),
                        "role": m.role,
                        "content": m.content,
                        "created_at": str(m.created_at),
                    }
                    for m in messages
                ],
            })

        # Memories
        memories = db.query(Memory).filter(Memory.user_id == user.id).all()
        mem_list = [
            {
                "id": str(m.id),
                "title": m.title,
                "content": m.content,
                "category": m.category,
                "importance_score": m.importance_score,
                "created_at": str(m.created_at),
            }
            for m in memories
        ]

        # Goals & Plans
        goals = db.query(Goal).filter(Goal.user_id == user.id).all()
        goal_list = []
        for g in goals:
            plans = db.query(GoalPlan).filter(GoalPlan.goal_id == g.id).all()
            goal_list.append({
                "id": str(g.id),
                "title": g.title,
                "description": g.description,
                "category": g.category,
                "status": g.status,
                "priority": g.priority,
                "progress": g.progress,
                "created_at": str(g.created_at),
                "plans": [
                    {
                        "id": str(p.id),
                        "vision": p.vision,
                        "strategy": p.strategy,
                        "milestones": [
                            {
                                "id": str(m.id),
                                "title": m.title,
                                "description": m.description,
                                "tasks": [
                                    {
                                        "id": str(t.id),
                                        "title": t.title,
                                        "completed": t.completed,
                                    }
                                    for t in (m.tasks or [])
                                ],
                            }
                            for m in (p.milestones or [])
                        ],
                    }
                    for p in plans
                ],
            })

        # Documents
        documents = db.query(Document).filter(Document.user_id == user.id).all()
        doc_list = [
            {
                "id": str(d.id),
                "filename": d.filename,
                "file_type": d.file_type,
                "size": d.size,
                "status": d.status,
                "created_at": str(d.created_at),
            }
            for d in documents
        ]

        # Brain Snapshot
        brain = db.query(BrainSnapshot).filter(BrainSnapshot.user_id == user.id).first()

        return {
            "exported_at": datetime.now(timezone.utc).isoformat(),
            "user": {
                "id": str(user.id),
                "name": user.name,
                "email": user.email,
                "username": user.username,
                "created_at": str(user.created_at),
                "profile": {
                    "bio": profile.bio if profile else None,
                    "learning_style": profile.learning_style if profile else None,
                    "preferred_language": profile.preferred_language if profile else None,
                } if profile else None,
                "identity_traits": [
                    {"trait": t.trait, "value": t.value, "confidence": t.confidence}
                    for t in identity_traits
                ],
            },
            "conversations": conv_list,
            "memories": mem_list,
            "goals": goal_list,
            "documents": doc_list,
            "brain_snapshot": brain.snapshot if brain else None,
        }

    @staticmethod
    def delete_user_account(db: Session, user: User) -> bool:
        """
        Permanently deletes a user account and purges all related database rows and local stored files.
        """
        user_id = user.id

        try:
            # 1. Purge document files on disk and document chunks
            user_docs = db.query(Document).filter(Document.user_id == user_id).all()
            for doc in user_docs:
                db.query(DocumentChunk).filter(DocumentChunk.document_id == doc.id).delete()
                # Remove file from storage if present
                file_candidate = settings.DOCUMENT_STORAGE / doc.filename
                if file_candidate.exists():
                    try:
                        os.remove(file_candidate)
                    except OSError:
                        pass
            db.query(Document).filter(Document.user_id == user_id).delete()

            # 2. Purge conversations & messages
            user_convs = db.query(Conversation).filter(Conversation.user_id == user_id).all()
            for conv in user_convs:
                db.query(ConversationMessage).filter(ConversationMessage.conversation_id == conv.id).delete()
            db.query(Conversation).filter(Conversation.user_id == user_id).delete()

            # 3. Purge goals, plans, milestones, tasks
            user_plans = db.query(GoalPlan).filter(GoalPlan.user_id == user_id).all()
            for plan in user_plans:
                plan_milestones = db.query(Milestone).filter(Milestone.plan_id == plan.id).all()
                for m in plan_milestones:
                    db.query(Task).filter(Task.milestone_id == m.id).delete()
                db.query(Milestone).filter(Milestone.plan_id == plan.id).delete()
            db.query(GoalPlan).filter(GoalPlan.user_id == user_id).delete()
            db.query(Goal).filter(Goal.user_id == user_id).delete()

            # 4. Purge memories, identity traits, profile, brain snapshots
            db.query(Memory).filter(Memory.user_id == user_id).delete()
            db.query(UserIdentity).filter(UserIdentity.user_id == user_id).delete()
            db.query(UserProfile).filter(UserProfile.user_id == user_id).delete()
            db.query(BrainSnapshot).filter(BrainSnapshot.user_id == user_id).delete()

            # 5. Purge user account
            db.delete(user)
            db.commit()

            logger.info(f"Successfully permanently deleted user account: {user_id}")
            return True

        except Exception as e:
            db.rollback()
            logger.exception(f"Failed to delete user account {user_id}: {e}")
            raise

