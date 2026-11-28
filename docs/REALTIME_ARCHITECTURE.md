# PricePulse real-time event architecture

## Active local pipeline

```text
Streamlit UI / external API clients
              |
              v
        FastAPI REST API
              |
      domain event publisher
              |
              v
      Apache Kafka topic
       pricepulse-events
              |
              v
      Realtime worker
       (Kafka consumer)
              |
       +------+------+
       |             |
       v             v
     Redis       SQLite alerts
 rolling windows  and audit data
       |
       v
 FastAPI /realtime/status
       |
       v
 Streamlit live dashboard (5-second polling)
```

### Events published

- `product.created`
- `product.updated`
- `product.deactivated`
- `order.created` (one event per order line)
- `inventory.updated`
- `competitor.price_updated`
- `price.approved`

### Flash-sale rule

The worker maintains a Redis sorted-set window for each product. It removes order events
older than `REALTIME_WINDOW_SECONDS` (default 300 seconds). When the number of order events
in the window reaches `FLASH_SALE_ORDER_THRESHOLD` (default 5), it creates a deduplicated
warning alert in SQLite and increments a Redis flash-alert counter.

This is an operational demo rule, not a trained anomaly detector. Tune the threshold and
window using real historical order rates before business use.

### Start locally

Recommended: install Docker Desktop, then run `run_realtime_windows.bat` or:

```powershell
docker compose up --build -d
docker compose ps
docker compose logs -f worker
```

Dashboard: http://localhost:8501
API docs: http://localhost:8000/docs

Stop services:

```powershell
docker compose down
```

Kafka and Redis data are stored in Docker named volumes. SQLite remains in `pricepulse.db`
and is mounted into both API and worker containers.

### Environment variables

| Variable | Default | Purpose |
|---|---:|---|
| `KAFKA_BOOTSTRAP_SERVERS` | `localhost:9092` | Kafka broker address |
| `KAFKA_TOPIC` | `pricepulse-events` | Domain event topic |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis connection |
| `REALTIME_WINDOW_SECONDS` | `300` | Rolling order window |
| `FLASH_SALE_ORDER_THRESHOLD` | `5` | Events needed to trigger alert |

### Important delivery boundaries

- Kafka + Redis + the worker are active in the Docker Compose runtime.
- The worker uses Redis sorted sets for rolling windows. This is a lightweight stream consumer,
  not a Flink cluster.
- `streaming/flink/flash_sale_flink.py` is an optional Apache Flink SQL starter. It requires
  a matching Flink Kafka connector JAR and a configured Flink runtime; it is not started by
  the default Compose stack.
- Streamlit refreshes the Dashboard and Flash Sale pages every five seconds while the live
  refresh option is enabled. This is polling, not a WebSocket push channel.
- The pipeline produces recommendations/alerts; it does not automatically change live prices.
- This local stack is not an audited sub-second SLA or a production high-availability system.\n