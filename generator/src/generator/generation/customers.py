
import logging
import random

from generator import config
from generator.models import Customer
from generator.generation.constants import FIRST_NAMES, LAST_NAMES


logger = logging.getLogger(__name__)


def generate_customers(count=200):
    rng = random.Random(config.RANDOM_SEED)
    customers = []

    for customer_id in range(1, count + 1):
        customer = Customer(
            customer_id=customer_id,
            first_name=rng.choice(FIRST_NAMES),
            last_name=rng.choice(LAST_NAMES),
            email=f"customer{customer_id}@example.com",
            phone=f"+7900{customer_id:07d}",
        )

        customers.append(customer)

    logger.info("Сгенерировано покупателей: %s", len(customers))

    return customers
