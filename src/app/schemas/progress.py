from pydantic import BaseModel


class ProgressOut(BaseModel):
    water_goal_ml: float
    water_logged_ml: float
    water_remaining_ml: float
    calorie_goal: float
    calories_logged: float
    calories_burned: float
    calories_balance: float
