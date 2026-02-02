"""baseline biblioteca

Revision ID: 406eb2cb8414
Revises: 4612be7b29cd
Create Date: 2026-02-01 22:19:33.798160

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '406eb2cb8414'
down_revision: Union[str, Sequence[str], None] = '4612be7b29cd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
