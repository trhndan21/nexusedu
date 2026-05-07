"""add_advisor_booking_links

Revision ID: 22ebcaba7d7c
Revises: 80f09dd4f98e
Create Date: 2026-05-07 10:04:11.498453

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '22ebcaba7d7c'
down_revision: Union[str, Sequence[str], None] = '80f09dd4f98e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table('advisors', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column('google_booking_url', sa.String(length=512), nullable=True),
        )
        batch_op.add_column(
            sa.Column('microsoft_booking_url', sa.String(length=512), nullable=True),
        )
        batch_op.add_column(
            sa.Column(
                'preferred_booking_provider',
                sa.String(length=16),
                nullable=True,
            ),
        )


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('advisors', schema=None) as batch_op:
        batch_op.drop_column('preferred_booking_provider')
        batch_op.drop_column('microsoft_booking_url')
        batch_op.drop_column('google_booking_url')
