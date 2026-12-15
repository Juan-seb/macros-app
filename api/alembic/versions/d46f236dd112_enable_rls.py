"""enable rls

Revision ID: d46f236dd112
Revises: 582a4333a5e2
Create Date: 2026-12-15 13:03:02.249105

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd46f236dd112'
down_revision: Union[str, Sequence[str], None] = '582a4333a5e2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# Enable Row Level Security (RLS) for the specified tables
def upgrade() -> None:
    for table in ("profile", "goal", "meal", "weight"):
        op.execute(f"ALTER TABLE public.{table} ENABLE ROW LEVEL SECURITY")


def downgrade() -> None:
    for table in ("profile", "goal", "meal", "weight"):
        op.execute(f"ALTER TABLE public.{table} DISABLE ROW LEVEL SECURITY")
