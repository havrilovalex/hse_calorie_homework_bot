from pydantic import BaseModel, Field


class ProfileInput(BaseModel):
    weight: float = Field(gt=0)
    height: float = Field(gt=0)
    age: int = Field(gt=0)
    activity_minutes: int = Field(ge=0)
    city: str = Field(min_length=1)
    calorie_goal: float | None = Field(default=None, gt=0)


class ProfileOut(BaseModel):
    telegram_id: int
    weight: float
    height: float
    age: int
    activity_minutes: int
    city: str
    calorie_goal: float
    water_goal: float
