
import logging
import random

from datetime import date

from generator import config
from generator.models import Courier
from generator.generation.constants import FIRST_NAMES, LAST_NAMES, DISTRICTS


logger = logging.getLogger(__name__)


def generate_couriers(count=30):
    rng = random.Random(config.RANDOM_SEED + 1)
    couriers = []

    vehicles = ["Пешком", "Велосипед", "Автомобиль", "Скутер"]

    for courier_id in range(1, count + 1):
        courier = Courier(
            courier_id=courier_id,
            first_name=rng.choice(FIRST_NAMES),
            last_name=rng.choice(LAST_NAMES),
            phone=f"+7910{courier_id:07d}",
            work_district=rng.choice(list(DISTRICTS.keys())),
            vehicle=rng.choice(vehicles),
            status="AVAILABLE",
            hired_at=date(
                rng.randint(2022, 2026),
                rng.randint(1, 12),
                rng.randint(1, 28),
            ),
        )

        couriers.append(courier)

    logger.info("Сгенерировано курьеров: %s", len(couriers))

    return couriers
