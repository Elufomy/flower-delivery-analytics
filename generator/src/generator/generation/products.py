
import logging
import random

from decimal import Decimal

from generator import config
from generator.models import Product
from generator.generation.constants import PRODUCT_CATEGORIES


logger = logging.getLogger(__name__)


def generate_products(count=50):
    rng = random.Random(config.RANDOM_SEED + 4)
    products = []

    categories = list(PRODUCT_CATEGORIES.items())

    for product_id in range(1, count + 1):
        # Равномерно распределяем товары по категориям
        category, kinds = categories[(product_id - 1) % len(categories)]
        kind = rng.choice(kinds)

        if category == "Букеты":
            price = rng.randint(1500, 7000)
        elif category == "Композиции":
            price = rng.randint(2500, 10000)
        elif category == "Комнатные растения":
            price = rng.randint(800, 5000)
        else:
            price = rng.randint(200, 3000)

        product = Product(
            product_id=product_id,
            name=f"{kind} №{product_id}",
            kind=kind,
            category=category,
            base_price=Decimal(price),
        )

        products.append(product)

    logger.info("Сгенерировано товаров: %s", len(products))

    return products
