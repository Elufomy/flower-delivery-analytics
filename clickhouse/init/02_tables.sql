
-- Покупатели
CREATE TABLE IF NOT EXISTS flowers.customers
(
    customer_id UInt32,
    first_name String,
    last_name String,
    email String,
    phone String
)
ENGINE = MergeTree
ORDER BY customer_id;


-- Курьеры
CREATE TABLE IF NOT EXISTS flowers.couriers
(
    courier_id UInt32,
    first_name String,
    last_name String,
    phone String,
    work_district LowCardinality(String),
    vehicle LowCardinality(String),
    status LowCardinality(String),
    hired_at Date
)
ENGINE = MergeTree
ORDER BY courier_id;


-- Магазины
CREATE TABLE IF NOT EXISTS flowers.shops
(
    shop_id UInt32,
    name String,
    city LowCardinality(String),
    district LowCardinality(String),
    address String,
    latitude Float64,
    longitude Float64,
    is_active UInt8
)
ENGINE = MergeTree
ORDER BY shop_id;


-- Расписание работы магазинов
CREATE TABLE IF NOT EXISTS flowers.shop_hours
(
    shop_id UInt32,
    day_of_week UInt8,
    opening_time Nullable(String),
    closing_time Nullable(String),
    is_closed UInt8,
    is_24_hours UInt8
)
ENGINE = MergeTree
ORDER BY (shop_id, day_of_week);


-- Товары
CREATE TABLE IF NOT EXISTS flowers.products
(
    product_id UInt32,
    name String,
    kind LowCardinality(String),
    category LowCardinality(String),
    base_price Decimal(10, 2)
)
ENGINE = MergeTree
ORDER BY product_id;


-- Ассортимент и наличие товаров в магазинах
CREATE TABLE IF NOT EXISTS flowers.shop_products
(
    shop_id UInt32,
    product_id UInt32,
    stock_quantity UInt32,
    price Decimal(10, 2),
    updated_at DateTime
)
ENGINE = MergeTree
ORDER BY (shop_id, product_id);


-- Заказы
CREATE TABLE IF NOT EXISTS flowers.orders
(
    order_id UInt64,
    customer_id UInt32,
    shop_id UInt32,
    courier_id Nullable(UInt32),

    created_at DateTime,
    assigned_at Nullable(DateTime),
    courier_arrived_at Nullable(DateTime),
    picked_up_at Nullable(DateTime),
    delivered_at Nullable(DateTime),

    delivery_address String,
    delivery_latitude Float64,
    delivery_longitude Float64,
    city LowCardinality(String),
    to_district LowCardinality(String),

    distance_km Float32,
    total_price Decimal(12, 2),
    delivery_minutes Nullable(UInt16),
    rating Nullable(UInt8),

    holiday UInt8,
    status LowCardinality(String),
    is_anomaly UInt8
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(created_at)
ORDER BY (city, created_at, order_id);


-- Товарные позиции в заказах
CREATE TABLE IF NOT EXISTS flowers.order_items
(
    order_item_id UInt64,
    order_id UInt64,
    product_id UInt32,
    quantity UInt16,
    unit_price Decimal(10, 2),
    line_total Decimal(12, 2)
)
ENGINE = MergeTree
ORDER BY (order_id, product_id);


-- Агрегаты по минутам
CREATE TABLE IF NOT EXISTS flowers.orders_per_minute
(
    minute DateTime,
    city LowCardinality(String),
    orders UInt64,
    revenue Decimal(18, 2),
    delivery_minutes_sum UInt64,
    rated_orders UInt64,
    rating_sum UInt64,
    anomalies UInt64
)
ENGINE = SummingMergeTree
ORDER BY (minute, city);
