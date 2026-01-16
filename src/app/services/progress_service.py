from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import UserProfile, UserStats
from app.schemas.progress import ProgressOut


class ProgressService:
    async def get_progress(
        self, session: AsyncSession, telegram_id: int
    ) -> ProgressOut | None:
        profile_result = await session.execute(
            select(UserProfile).where(UserProfile.telegram_id == telegram_id)
        )
        profile = profile_result.scalars().first()
        if profile is None:
            return None

        stats_result = await session.execute(
            select(UserStats).where(UserStats.profile_id == profile.id)
        )
        stats = stats_result.scalars().first()
        if stats is None:
            stats = UserStats(profile_id=profile.id)
            session.add(stats)
            await session.commit()

        water_remaining = max(profile.water_goal - stats.logged_water_ml, 0)
        calories_balance = stats.logged_calories - stats.burned_calories

        return ProgressOut(
            water_goal_ml=profile.water_goal,
            water_logged_ml=stats.logged_water_ml,
            water_remaining_ml=water_remaining,
            calorie_goal=profile.calorie_goal,
            calories_logged=stats.logged_calories,
            calories_burned=stats.burned_calories,
            calories_balance=calories_balance,
        )
