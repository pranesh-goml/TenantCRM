"""add role column to users table

Revision ID: c1d2e3f4a5b6
Revises: 51cb36c4f852
Create Date: 2026-07-28 09:43:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c1d2e3f4a5b6'
down_revision: Union[str, Sequence[str], None] = '51cb36c4f852'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'users',
        sa.Column('role', sa.String(length=50), nullable=False, server_default='user')
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users', 'role')
