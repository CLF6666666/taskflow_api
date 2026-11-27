"""initial baseline (existing schema)

建立迁移基线：项目最初用 SQLModel create_all 建表，
接入 Alembic 时数据库已有结构，故用空迁移作为起点。
此后所有结构变更都通过新的 revision 管理。

Revision ID: af13c477e2cd
Revises:
Create Date: 2026-11-27 12:41:23.687093

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'af13c477e2cd'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
