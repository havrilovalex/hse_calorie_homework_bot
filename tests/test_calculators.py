from app.services.calculators import (
    calculate_calorie_goal,
    calculate_water_goal,
    calculate_workout_burn,
    calculate_workout_water,
)


def test_calculate_water_goal():
    assert calculate_water_goal(70, 60, None) == 70 * 30 + 1000
    assert calculate_water_goal(70, 0, 26) == 70 * 30 + 500


def test_calculate_calorie_goal():
    result = calculate_calorie_goal(80, 180, 30, 60)
    assert result > 0


def test_calculate_workout():
    rates = {"running": 10, "default": 5}
    assert calculate_workout_burn("running", 30, rates) == 300
    assert calculate_workout_burn("unknown", 30, rates) == 150
    assert calculate_workout_water(60) == 400
