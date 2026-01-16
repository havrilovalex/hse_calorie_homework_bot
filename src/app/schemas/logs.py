from pydantic import BaseModel, Field


class WaterLogInput(BaseModel):
    amount_ml: float = Field(gt=0)


class FoodLogInput(BaseModel):
    product_name: str = Field(min_length=1)
    grams: float = Field(gt=0)


class WorkoutLogInput(BaseModel):
    workout_type: str = Field(min_length=1)
    minutes: int = Field(gt=0)
