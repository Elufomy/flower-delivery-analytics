
import os
from pathlib import Path

from dotenv import load_dotenv


# Находим корневую папку проекта
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Загружаем настройки из .env
load_dotenv(PROJECT_ROOT / ".env")


# Настройки ClickHouse
CLICKHOUSE_HOST = os.getenv("CLICKHOUSE_HOST", "localhost")
CLICKHOUSE_PORT = int(os.getenv("CLICKHOUSE_PORT", "8123"))
CLICKHOUSE_USER = os.getenv("CLICKHOUSE_USER", "default")
CLICKHOUSE_PASSWORD = os.getenv("CLICKHOUSE_PASSWORD", "")
CLICKHOUSE_DATABASE = os.getenv("CLICKHOUSE_DATABASE", "flowers")


# Настройки генерации данных
GENERATION_INTERVAL = float(os.getenv("GENERATION_INTERVAL", "1.0"))
GENERATION_INTENSITY = int(os.getenv("GENERATION_INTENSITY", "5"))
BATCH_SIZE = int(os.getenv("BATCH_SIZE", "100"))
RANDOM_SEED = int(os.getenv("RANDOM_SEED", "42"))
