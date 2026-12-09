
-- Удаляем старое представление, если оно уже существует
DROP TABLE IF EXISTS flowers.orders_per_minute_mv;


-- Агрегация заказов по минутам и городам
CREATE MATERIALIZED VIEW flowers.orders_per_minute_mv
TO flowers.orders_per_minute
AS
SELECT
    toStartOfMinute(created_at) AS minute,
    city,

    count() AS orders,
    sum(total_price) AS revenue,

    sum(ifNull(delivery_minutes, 0)) AS delivery_minutes_sum,

    countIf(isNotNull(rating)) AS rated_orders,
    sum(ifNull(rating, 0)) AS rating_sum,

    sum(is_anomaly) AS anomalies

FROM flowers.orders

GROUP BY
    minute,
    city;
