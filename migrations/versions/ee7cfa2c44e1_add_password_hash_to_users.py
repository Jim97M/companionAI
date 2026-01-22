"""add password_hash to users

Revision ID: ee7cfa2c44e1
Revises: 08a80fa3715f
Create Date: 2025-08-23 09:44:26.881031

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ee7cfa2c44e1'
down_revision: Union[str, Sequence[str], None] = '08a80fa3715f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade():
    op.add_column(
        "users",
        sa.Column("password_hash", sa.String(), nullable=True)
    )


def downgrade():
    op.drop_column("users", "password_hash")
