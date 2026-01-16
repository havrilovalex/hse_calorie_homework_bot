from sqlalchemy import Float, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class UserStats(Base):
    __tablename__ = "user_stats"

    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(
        ForeignKey("user_profiles.id"), unique=True
    )
    logged_water_ml: Mapped[float] = mapped_column(Float, default=0)
    logged_calories: Mapped[float] = mapped_column(Float, default=0)
    burned_calories: Mapped[float] = mapped_column(Float, default=0)

    profile = relationship("UserProfile", back_populates="stats")
