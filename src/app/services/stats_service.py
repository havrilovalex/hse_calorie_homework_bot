import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import FoodLog, UserProfile, UserStats, WorkoutLog
from app.services.calculators import calculate_workout_burn, calculate_workout_water


class StatsService:
    def __init__(self, kcal_per_minute: dict[str, float]):
        self._kcal_per_minute = kcal_per_minute
        self._logger = logging.getLogger("app.stats")

    async def get_profile(
        self, session: AsyncSession, telegram_id: int
    ) -> UserProfile | None:
        result = await session.execute(
            select(UserProfile).where(UserProfile.telegram_id == telegram_id)
        )
        return result.scalars().first()

    async def get_stats(self, session: AsyncSession, profile_id: int) -> UserStats:
        result = await session.execute(
            select(UserStats).where(UserStats.profile_id == profile_id)
        )
        stats = result.scalars().first()
        if stats is None:
            stats = UserStats(profile_id=profile_id)
            session.add(stats)
            await session.flush()
        return stats

    async def log_water(
        self, session: AsyncSession, profile: UserProfile, amount_ml: float
    ) -> UserStats:
        stats = await self.get_stats(session, profile.id)
        stats.logged_water_ml += amount_ml
        self._logger.info(
            "water_logged",
            extra={
                "data": {
                    "profile_id": profile.id,
                    "amount_ml": amount_ml,
                    "total": stats.logged_water_ml,
                }
            },
        )
        await session.commit()
        await session.refresh(stats)
        return stats

    async def log_food(
        self,
        session: AsyncSession,
        profile: UserProfile,
        product_name: str,
        grams: float,
        calories: float,
    ) -> FoodLog:
        stats = await self.get_stats(session, profile.id)
        stats.logged_calories += calories
        self._logger.info(
            "food_logged",
            extra={
                "data": {
                    "profile_id": profile.id,
                    "product_name": product_name,
                    "grams": grams,
                    "calories": calories,
                    "total": stats.logged_calories,
                }
            },
        )
        food_log = FoodLog(
            profile_id=profile.id,
            product_name=product_name,
            grams=grams,
            calories=calories,
        )
        session.add(food_log)
        await session.commit()
        await session.refresh(food_log)
        return food_log

    async def log_workout(
        self, session: AsyncSession, profile: UserProfile, workout_type: str, minutes: int
    ) -> WorkoutLog:
        burned = calculate_workout_burn(
            workout_type, minutes, self._kcal_per_minute
        )
        extra_water = calculate_workout_water(minutes)
        stats = await self.get_stats(session, profile.id)
        stats.burned_calories += burned
        self._logger.info(
            "workout_logged",
            extra={
                "data": {
                    "profile_id": profile.id,
                    "workout_type": workout_type,
                    "minutes": minutes,
                    "burned": burned,
                    "total_burned": stats.burned_calories,
                }
            },
        )
        workout_log = WorkoutLog(
            profile_id=profile.id,
            workout_type=workout_type,
            minutes=minutes,
            burned_calories=burned,
            extra_water_ml=extra_water,
        )
        session.add(workout_log)
        await session.commit()
        await session.refresh(workout_log)
        return workout_log
