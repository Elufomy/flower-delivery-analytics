
import logging
import time
from typing import Callable, TypeVar


T = TypeVar("T")

logger = logging.getLogger(__name__)


def retry_call(
    operation: Callable[..., T],
    *args,
    max_attempts: int = 5,
    initial_delay: float = 1.0,
    backoff_factor: float = 2.0,
    **kwargs,
) -> T:
    if max_attempts < 1:
        raise ValueError("max_attempts должен быть не меньше 1")

    if initial_delay < 0:
        raise ValueError("initial_delay не может быть отрицательным")

    if backoff_factor < 1:
        raise ValueError("backoff_factor должен быть не меньше 1")

    delay = initial_delay

    for attempt in range(1, max_attempts + 1):
        try:
            return operation(*args, **kwargs)

        except Exception:
            if attempt == max_attempts:
                logger.exception(
                    "Операция завершилась ошибкой после %s попыток",
                    max_attempts,
                )
                raise

            logger.warning(
                "Попытка %s из %s не удалась. "
                "Повтор через %.1f сек.",
                attempt,
                max_attempts,
                delay,
                exc_info=True,
            )

            time.sleep(delay)
            delay *= backoff_factor  # Увеличиваем задержку после каждой неудачи
