from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import UserProfile, UserStats
from app.schemas.profile import ProfileInput
from app.services.calculators import (
    calculate_calorie_goal,
    calculate_water_goal,
)
from app.services.weather_service import WeatherService


class ProfileService:
    def __init__(self, weather_service: WeatherService):
        self._weather_service = weather_service

    async def get_profile(
        self, session: AsyncSession, telegram_id: int
    ) -> UserProfile | None:
        result = await session.execute(
            select(UserProfile).where(UserProfile.telegram_id == telegram_id)
        )
        return result.scalars().first()

    async def upsert_profile(
        self,
        session: AsyncSession,
        telegram_id: int,
        data: ProfileInput,
    ) -> UserProfile:
        temperature = await self._weather_service.get_temperature(data.city)
        water_goal = calculate_water_goal(data.weight, data.activity_minutes, temperature)
        calorie_goal = (
            data.calorie_goal
            if data.calorie_goal is not None
            else calculate_calorie_goal(
                data.weight, data.height, data.age, data.activity_minutes
            )
        )

        profile = await self.get_profile(session, telegram_id)
        if profile is None:
            profile = UserProfile(
                telegram_id=telegram_id,
                weight=data.weight,
                height=data.height,
                age=data.age,
                activity_minutes=data.activity_minutes,
                city=data.city,
                calorie_goal=calorie_goal,
                water_goal=water_goal,
            )
            session.add(profile)
            await session.flush()
            session.add(UserStats(profile_id=profile.id))
        else:
            profile.weight = data.weight
            profile.height = data.height
            profile.age = data.age
            profile.activity_minutes = data.activity_minutes
            profile.city = data.city
            profile.calorie_goal = calorie_goal
            profile.water_goal = water_goal

        await session.commit()
        await session.refresh(profile)
        return profile
