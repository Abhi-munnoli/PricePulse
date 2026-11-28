"""Optional Apache Flink SQL starter for five-minute sliding order windows.

Run inside a PyFlink 1.19/1.20 environment with the matching Flink Kafka SQL
connector JAR available in the Flink lib directory. This is an extension starter;
the default runnable local pipeline is Kafka -> backend.app.realtime_worker -> Redis.
"""
from pyflink.table import EnvironmentSettings, TableEnvironment

settings = EnvironmentSettings.in_streaming_mode()
t_env = TableEnvironment.create(settings)

t_env.execute_sql("""
CREATE TABLE pricepulse_orders (
    event_id STRING,
    event_type STRING,
    occurred_at TIMESTAMP(3),
    product_id STRING,
    quantity INT,
    event_time AS occurred_at,
    WATERMARK FOR event_time AS event_time - INTERVAL '2' SECOND
) WITH (
    'connector' = 'kafka',
    'topic' = 'pricepulse-events',
    'properties.bootstrap.servers' = 'kafka:9092',
    'properties.group.id' = 'pricepulse-flink-flash-sale',
    'scan.startup.mode' = 'latest-offset',
    'format' = 'json',
    'json.ignore-parse-errors' = 'true'
)
""")

# HOP is a sliding event-time window: 1-minute slide, 5-minute window.
result = t_env.sql_query("""
SELECT
    product_id,
    window_start,
    window_end,
    COUNT(*) AS order_events,
    SUM(COALESCE(quantity, 1)) AS units_ordered
FROM TABLE(
    HOP(TABLE pricepulse_orders, DESCRIPTOR(event_time),
        INTERVAL '1' MINUTE, INTERVAL '5' MINUTE)
)
WHERE event_type = 'order.created'
GROUP BY product_id, window_start, window_end
HAVING COUNT(*) >= 5
""")
result.execute().print()
