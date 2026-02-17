"""add content column to posts table

Revision ID: 8589b388aa40
Revises: 16be964d15b7
Create Date: 2026-02-16 18:18:10.236149

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8589b388aa40'
down_revision: Union[str, Sequence[str], None] = '16be964d15b7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
