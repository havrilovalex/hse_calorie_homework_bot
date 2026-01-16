import logging

logger = logging.getLogger("app.calculators")


def calculate_water_goal(
    weight: float,
    activity_minutes: int,
    temperature_c: float | None,
) -> float:
    base = weight * 30
    activity_bonus = (activity_minutes // 30) * 500
    weather_bonus = 0
    if temperature_c is not None:
        if temperature_c >= 30:
            weather_bonus = 1000
        elif temperature_c >= 25:
            weather_bonus = 500
    total = float(base + activity_bonus + weather_bonus)
    logger.info(
        "water_goal_calculated",
        extra={
            "data": {
                "weight": weight,
                "activity_minutes": activity_minutes,
                "temperature_c": temperature_c,
                "total": total,
            }
        },
    )
    return total


def calculate_calorie_goal(
    weight: float,
    height: float,
    age: int,
    activity_minutes: int,
) -> float:
    base = 10 * weight + 6.25 * height - 5 * age
    activity_bonus = (activity_minutes // 30) * 200
    total = float(base + activity_bonus)
    logger.info(
        "calorie_goal_calculated",
        extra={
            "data": {
                "weight": weight,
                "height": height,
                "age": age,
                "activity_minutes": activity_minutes,
                "total": total,
            }
        },
    )
    return total


def calculate_workout_burn(
    workout_type: str,
    minutes: int,
    kcal_per_minute: dict[str, float],
) -> float:
    rate = kcal_per_minute.get(workout_type.lower(), kcal_per_minute["default"])
    return float(rate * minutes)


def calculate_workout_water(minutes: int) -> float:
    return float((minutes // 30) * 200)
