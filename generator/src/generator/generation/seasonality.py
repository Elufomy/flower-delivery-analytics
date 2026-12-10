
from datetime import datetime


def get_seasonality_multiplier(
    current_time: datetime,
    holiday: bool = False,
) -> float:
    hour = current_time.hour
    weekday = current_time.weekday()

    # Коэффициент в зависимости от времени суток
    if 0 <= hour < 6:
        time_multiplier = 0.1
    elif 6 <= hour < 9:
        time_multiplier = 0.4
    elif 9 <= hour < 12:
        time_multiplier = 0.9
    elif 12 <= hour < 14:
        time_multiplier = 1.3
    elif 14 <= hour < 17:
        time_multiplier = 1.0
    elif 17 <= hour < 21:
        time_multiplier = 1.5
    elif 21 <= hour < 23:
        time_multiplier = 0.7
    else:
        time_multiplier = 0.3

    # В выходные спрос немного выше
    day_multiplier = 1.2 if weekday >= 5 else 1.0

    # В праздники спрос заметно увеличивается
    holiday_multiplier = 1.8 if holiday else 1.0

    return (
        time_multiplier
        * day_multiplier
        * holiday_multiplier
    )
