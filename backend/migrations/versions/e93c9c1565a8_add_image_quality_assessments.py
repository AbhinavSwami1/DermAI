"""add image quality assessments

Revision ID: e93c9c1565a8
Revises: cf242a5da3ba
Create Date: 2026-11-01 20:53:26.882084

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = 'e93c9c1565a8'
down_revision: Union[str, Sequence[str], None] = 'cf242a5da3ba'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('image_quality_assessments',
    sa.Column('assessment_id', sa.UUID(), nullable=False),
    sa.Column('image_id', sa.UUID(), nullable=False),
    sa.Column('blur_score', sa.Float(), nullable=False),
    sa.Column('brightness_mean', sa.Float(), nullable=False),
    sa.Column('dark_pixel_percentage', sa.Float(), nullable=False),
    sa.Column('bright_pixel_percentage', sa.Float(), nullable=False),
    sa.Column('quality_status', sa.String(length=40), nullable=False),
    sa.Column('quality_flags', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('algorithm_version', sa.String(length=40), nullable=False),
    sa.Column('assessed_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['image_id'], ['images.image_id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('assessment_id')
    )
    op.create_index(op.f('ix_image_quality_assessments_image_id'), 'image_quality_assessments', ['image_id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f('ix_image_quality_assessments_image_id'), table_name='image_quality_assessments')
    op.drop_table('image_quality_assessments')
