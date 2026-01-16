from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(Integer, unique=True, index=True)

    weight: Mapped[float] = mapped_column(Float)
    height: Mapped[float] = mapped_column(Float)
    age: Mapped[int] = mapped_column(Integer)
    activity_minutes: Mapped[int] = mapped_column(Integer)
    city: Mapped[str] = mapped_column(String(128))
    calorie_goal: Mapped[float] = mapped_column(Float)
    water_goal: Mapped[float] = mapped_column(Float)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    stats = relationship("UserStats", back_populates="profile", uselist=False)
    food_logs = relationship("FoodLog", back_populates="profile")
    workout_logs = relationship("WorkoutLog", back_populates="profile")
