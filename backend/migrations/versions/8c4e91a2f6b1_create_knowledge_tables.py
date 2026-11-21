"""create knowledge document tables

Revision ID: 8c4e91a2f6b1
Revises: 7bd77e129d8d
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from pgvector.sqlalchemy import Vector


# Revision identifiers
revision: str = "8c4e91a2f6b1"
down_revision: Union[str, Sequence[str], None] = "7bd77e129d8d"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    # Enable PostgreSQL vector extension
    op.execute(
        "CREATE EXTENSION IF NOT EXISTS vector"
    )

    # ---------------------------------------------
    # Documents
    # ---------------------------------------------

    op.create_table(
        "documents",

        sa.Column(
            "user_id",
            sa.UUID(as_uuid=True),
            sa.ForeignKey("users.id"),
            nullable=False,
        ),

        sa.Column(
            "filename",
            sa.String(length=255),
            nullable=False,
        ),

        sa.Column(
            "title",
            sa.String(length=255),
            nullable=False,
        ),

        sa.Column(
            "file_type",
            sa.String(length=30),
            nullable=False,
        ),

        sa.Column(
            "size",
            sa.Integer(),
            nullable=True,
        ),

        sa.Column(
            "status",
            sa.String(length=30),
            nullable=True,
            server_default="processing",
        ),

        # BaseModel
        sa.Column(
            "id",
            sa.UUID(as_uuid=True),
            primary_key=True,
            nullable=False,
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )

    # ---------------------------------------------
    # Document Chunks
    # ---------------------------------------------

    op.create_table(
        "document_chunks",

        sa.Column(
            "document_id",
            sa.UUID(as_uuid=True),
            sa.ForeignKey("documents.id"),
            nullable=True,
        ),

        sa.Column(
            "chunk_index",
            sa.Integer(),
            nullable=True,
        ),

        sa.Column(
            "text",
            sa.Text(),
            nullable=True,
        ),

        # Gemini embedding dimension = 768
        sa.Column(
            "embedding",
            Vector(768),
            nullable=True,
        ),

        # BaseModel
        sa.Column(
            "id",
            sa.UUID(as_uuid=True),
            primary_key=True,
            nullable=False,
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )


def downgrade() -> None:

    op.drop_table("document_chunks")

    op.drop_table("documents")
