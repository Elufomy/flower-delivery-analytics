
import logging
import random

from datetime import datetime
from decimal import Decimal

from generator import config
from generator.models import Shop, ShopHours, ShopProduct
from generator.generation.constants import CITY, DISTRICTS, STREETS


logger = logging.getLogger(__name__)


def generate_shops(count=10):
    """Создаёт список синтетических цветочных магазинов."""

    rng = random.Random(config.RANDOM_SEED + 2)
    shops = []

    shop_names = [
        "Цветочный дворик",
        "Букетная",
        "Лепесток",
        "Роза ветров",
        "Цветочная история",
        "Флора",
        "Белый сад",
        "Мир цветов",
        "Бутон",
        "Цветочный дом",
    ]

    districts = list(DISTRICTS.items())

    for shop_id in range(1, count + 1):
        district, coordinates = districts[(shop_id - 1) % len(districts)]
        latitude, longitude = coordinates

        shop = Shop(
            shop_id=shop_id,
            name=shop_names[(shop_id - 1) % len(shop_names)],
            city=CITY,
            district=district,
            address=f"{rng.choice(STREETS)}, {rng.randint(1, 150)}",
            latitude=latitude + rng.uniform(-0.005, 0.005),
            longitude=longitude + rng.uniform(-0.005, 0.005),
            is_active=1,
        )

        shops.append(shop)

    logger.info("Сгенерировано магазинов: %s", len(shops))

    return shops


def generate_shop_hours(shops):
    """Создаёт расписание работы для каждого магазина."""

    rng = random.Random(config.RANDOM_SEED + 3)
    schedules = []

    for shop in shops:
        is_24_hours = rng.random() < 0.1

        for day in range(7):
            is_closed = not is_24_hours and rng.random() < 0.1

            if is_24_hours or is_closed:
                opening_time = None
                closing_time = None
            else:
                opening_hour = rng.choice([8, 9, 10])
                closing_hour = rng.choice([19, 20, 21, 22])

                opening_time = f"{opening_hour:02d}:00:00"
                closing_time = f"{closing_hour:02d}:00:00"

            schedule = ShopHours(
                shop_id=shop.shop_id,
                day_of_week=day,
                opening_time=opening_time,
                closing_time=closing_time,
                is_closed=int(is_closed),
                is_24_hours=int(is_24_hours),
            )

            schedules.append(schedule)

    logger.info(
        "Сгенерировано записей расписания: %s",
        len(schedules),
    )

    return schedules


def generate_shop_products(shops, products):
    """Создаёт ассортимент и остатки товаров в магазинах."""

    rng = random.Random(config.RANDOM_SEED + 5)
    shop_products = []

    for shop in shops:
        assortment_size = rng.randint(
            max(1, int(len(products) * 0.7)),
            len(products),
        )

        assortment = rng.sample(products, assortment_size)

        for product in assortment:
            price_percent = rng.randint(90, 115)

            price = (
                product.base_price
                * Decimal(price_percent)
                / Decimal(100)
            ).quantize(Decimal("0.01"))

            shop_product = ShopProduct(
                shop_id=shop.shop_id,
                product_id=product.product_id,
                stock_quantity=rng.randint(0, 30),
                price=price,
                updated_at=datetime.now(),
            )

            shop_products.append(shop_product)

    logger.info(
        "Сгенерировано записей ассортимента: %s",
        len(shop_products),
    )

    return shop_products
