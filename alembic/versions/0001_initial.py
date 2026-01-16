"""initial

Revision ID: 0001_initial
Revises: 
Create Date: 2026-01-16
"""

from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "user_profiles",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("telegram_id", sa.Integer(), nullable=False),
        sa.Column("weight", sa.Float(), nullable=False),
        sa.Column("height", sa.Float(), nullable=False),
        sa.Column("age", sa.Integer(), nullable=False),
        sa.Column("activity_minutes", sa.Integer(), nullable=False),
        sa.Column("city", sa.String(length=128), nullable=False),
        sa.Column("calorie_goal", sa.Float(), nullable=False),
        sa.Column("water_goal", sa.Float(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.UniqueConstraint("telegram_id"),
    )
    op.create_index(
        "ix_user_profiles_telegram_id",
        "user_profiles",
        ["telegram_id"],
        unique=False,
    )
    op.create_table(
        "user_stats",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("profile_id", sa.Integer(), nullable=False),
        sa.Column("logged_water_ml", sa.Float(), nullable=False, server_default="0"),
        sa.Column("logged_calories", sa.Float(), nullable=False, server_default="0"),
        sa.Column("burned_calories", sa.Float(), nullable=False, server_default="0"),
        sa.ForeignKeyConstraint(["profile_id"], ["user_profiles.id"]),
        sa.UniqueConstraint("profile_id"),
    )
    op.create_table(
        "food_logs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("profile_id", sa.Integer(), nullable=False),
        sa.Column("product_name", sa.String(length=256), nullable=False),
        sa.Column("grams", sa.Float(), nullable=False),
        sa.Column("calories", sa.Float(), nullable=False),
        sa.Column("logged_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["profile_id"], ["user_profiles.id"]),
    )
    op.create_table(
        "workout_logs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("profile_id", sa.Integer(), nullable=False),
        sa.Column("workout_type", sa.String(length=64), nullable=False),
        sa.Column("minutes", sa.Integer(), nullable=False),
        sa.Column("burned_calories", sa.Float(), nullable=False),
        sa.Column("extra_water_ml", sa.Float(), nullable=False),
        sa.Column("logged_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["profile_id"], ["user_profiles.id"]),
    )


def downgrade() -> None:
    op.drop_table("workout_logs")
    op.drop_table("food_logs")
    op.drop_table("user_stats")
    op.drop_index("ix_user_profiles_telegram_id", table_name="user_profiles")
    op.drop_table("user_profiles")
