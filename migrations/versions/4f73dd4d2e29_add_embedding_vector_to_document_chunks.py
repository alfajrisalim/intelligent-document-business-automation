"""add embedding vector to document chunks

Revision ID: 4f73dd4d2e29
Revises: 7b74f45ecf95
Create Date: 2026-12-08 20:33:56.402377

"""
from typing import Sequence, Union

import pgvector.sqlalchemy
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4f73dd4d2e29'
down_revision: Union[str, Sequence[str], None] = '7b74f45ecf95'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('document_chunks', sa.Column('embedding', pgvector.sqlalchemy.vector.VECTOR(dim=768), nullable=True))
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_column('document_chunks', 'embedding')
    # ### end Alembic commands ###
