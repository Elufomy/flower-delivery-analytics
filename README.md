# Flower Delivery Analytics

Учебный проект по созданию end-to-end системы сбора, хранения и анализа потоковых данных для сервиса доставки цветов и подарков.

## О проекте

Система моделирует работу сервиса доставки: покупатели оформляют заказы, магазины готовят товары, а курьеры доставляют их по указанным адресам.

Цель проекта — построить систему, которая генерирует поток событий, сохраняет данные в аналитической базе, рассчитывает агрегаты и предоставляет инструменты для исследования результатов.

**Основные возможности системы:**
- генерация реалистичных данных о работе сервиса;
- потоковая загрузка данных в ClickHouse;
- автоматическое построение агрегатов;
- анализ показателей и поиск аномалий;
- визуализация результатов в Apache Superset;
- дополнительный анализ в Jupyter Notebook;
- запуск компонентов с помощью Docker Compose.

## Архитектура

```mermaid
flowchart LR
    G[Python Generator] -->|Поток событий| CH[(ClickHouse)]
    CH --> MV[Materialized View]
    MV --> A[(Агрегаты)]
    CH --> S[Apache Superset]
    A --> S
    CH --> J[Jupyter Notebook]
    S --> PG[(PostgreSQL)]
    S --> R[(Redis)]
```

| Компонент | Назначение |
| --- | --- |
| Python Generator | Создание и отправка потоковых данных |
| ClickHouse | Хранение и аналитическая обработка |
| Materialized View | Автоматическое обновление агрегированных данных |
| Apache Superset | Интерактивные дашборды и визуализация |
| PostgreSQL | Хранение метаданных Superset |
| Redis | Кэширование и вспомогательные задачи |
| Jupyter Notebook | SQL-анализ, графики и выводы |
| Docker Compose | Совместный запуск сервисов |

## Модель данных

Основная сущность системы — заказ (`orders`). Каждый заказ связан с покупателем, магазином и курьером и может включать несколько товаров.

Для описания предметной области используются справочники покупателей, курьеров, магазинов и товаров, а также таблицы расписания магазинов, ассортимента и состава заказов.

```mermaid
erDiagram
    CUSTOMERS {
        int customer_id PK
        string first_name
        string last_name
        string email
        string phone
    }

    COURIERS {
        int courier_id PK
        string first_name
        string last_name
        string phone
        string work_district
        string vehicle
        string status
        datetime hired_at
    }

    SHOPS {
        int shop_id PK
        string name
        string city
        string district
        string address
        float latitude
        float longitude
        boolean is_active
    }

    SHOP_HOURS {
        int shop_id PK, FK
        int day_of_week PK
        time opening_time
        time closing_time
        boolean is_closed
        boolean is_24_hours
    }

    PRODUCTS {
        int product_id PK
        string name
        string kind
        string category
        decimal base_price
    }

    SHOP_PRODUCTS {
        int shop_id PK, FK
        int product_id PK, FK
        int stock_quantity
        decimal price
        datetime updated_at
    }

    ORDERS {
        int order_id PK
        int customer_id FK
        int shop_id FK
        int courier_id FK
        datetime created_at
        datetime assigned_at
        datetime courier_arrived_at
        datetime picked_up_at
        datetime delivered_at
        string delivery_address
        float delivery_latitude
        float delivery_longitude
        string city
        string to_district
        float distance_km
        decimal total_price
        int delivery_minutes
        int rating
        boolean holiday
        string status
        boolean is_anomaly
    }

    ORDER_ITEMS {
        int order_item_id PK
        int order_id FK
        int product_id FK
        int quantity
        decimal unit_price
        decimal line_total
    }

    CUSTOMERS ||--o{ ORDERS : оформляет
    COURIERS ||--o{ ORDERS : доставляет
    SHOPS ||--o{ ORDERS : выполняет
    SHOPS ||--o{ SHOP_HOURS : работает
    SHOPS ||--o{ SHOP_PRODUCTS : предлагает
    PRODUCTS ||--o{ SHOP_PRODUCTS : продаётся_в
    ORDERS ||--|{ ORDER_ITEMS : содержит
    PRODUCTS ||--o{ ORDER_ITEMS : входит_в
```

**Основные бизнес-правила:**
- один заказ оформляется в одном магазине;
- один заказ доставляет один курьер;
- заказ может содержать несколько товарных позиций;
- магазин выбирается с учётом наличия товаров, расстояния и расписания;
- один курьер может выполнять не более одного активного заказа одновременно;
- отменённые и отклонённые заказы сохраняются в данных.

## Генерация и аналитика

Генератор формирует несколько связанных потоков данных. При моделировании спроса учитываются время суток, сезонность, праздники, доступность товаров и курьеров. В данные также закладываются искусственные аномалии.

Загрузка выполняется пакетами. Параметры генерации задаются через переменные окружения; для устойчивости предусматриваются повторные попытки подключения и корректное завершение работы.

ClickHouse хранит исходные данные, а Materialized View формирует агрегаты для анализа. В Superset планируется дашборд с показателями заказов, выручки, категорий, времени доставки и аномалий. В Jupyter Notebook будут подготовлены SQL-запросы, графики и аналитические выводы.

## Технологии

| Область | Инструменты |
| --- | --- |
| Генерация данных | Python |
| Аналитическая база данных | ClickHouse |
| Потоковая агрегация | Materialized View, SummingMergeTree |
| BI | Apache Superset |
| Анализ | Jupyter Notebook, SQL, Matplotlib / Plotly |
| Инфраструктура | Docker Compose |
| Контроль версий | Git, GitHub |

## Этапы реализации

Статусы обновляются по мере выполнения проекта.

| № | Этап | Что входит | Статус |
| ---: | --- | --- | --- |
| 1 | Подготовка проекта | Структура репозитория, Git, Docker, конфигурация окружения | Выполнено частично |
| 2 | База данных | Модель данных, таблицы ClickHouse, движки, Materialized View | В работе |
| 3 | Генератор данных | Генерация связанных данных, сезонность, аномалии, пакетная загрузка | Не начато |
| 4 | Потоковая обработка | Проверка поступления данных, агрегатов и устойчивости загрузки | Не начато |
| 5 | Apache Superset | Подключение к ClickHouse, настройка дашборда и фильтров | Не начато |
| 6 | Jupyter Notebook | Подключение к базе, SQL-запросы, графики и выводы | Не начато |
| 7 | Интеграция и тестирование | Запуск всей системы, healthchecks, volumes, проверка сохранности данных | Не начато |
| 8 | Документация и демонстрация | README, скриншоты, описание запуска и подготовка к защите | В работе |

**Текущий результат:** создан GitHub-репозиторий, подготовлена структура проекта, настроен и запущен ClickHouse в Docker Compose. Модель данных согласована; её актуализация в SQL-файлах и дальнейшая реализация компонентов выполняются по этапам.

## Запуск

После настройки всех компонентов система будет запускаться одной командой:

```bash
docker compose up -d --build
```

Перед первым запуском необходимо создать `.env` на основе `.env.example` и заполнить необходимые параметры.

В Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Проверка состояния контейнеров:

```bash
docker compose ps
```

Остановка сервисов без удаления сохранённых данных:

```bash
docker compose down
```

Для хранения данных используются Docker volumes. Команду `docker compose down -v` не следует выполнять, если требуется сохранить данные.

> На текущем этапе проверен запуск ClickHouse. Полный запуск системы станет доступен после настройки остальных компонентов.

## Основные адреса сервисов

| Сервис | Порт |
| --- | ---: |
| ClickHouse HTTP | `8123` |
| ClickHouse Native | `9000` |
| Apache Superset | `8088` |
| Jupyter Notebook | `8888` |
| PostgreSQL | `5432` |
| Redis | `6379` |

Порты указаны для планируемой конфигурации. Внутренние сервисы могут быть доступны только внутри Docker-сети. Учётные данные для локального доступа будут добавлены после настройки сервисов; реальные пароли не хранятся в Git.

## Структура проекта

```text
flower_delivery/
├── clickhouse/
│   └── init/
├── generator/
│   └── src/generator/
├── jupyter/
├── notebooks/
├── superset/
├── docs/
│   └── screenshots/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

Все данные проекта генерируются искусственно и не относятся к реальным покупателям, магазинам или курьерам.
