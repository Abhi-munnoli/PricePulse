"""PricePulse Kafka -> Redis stream processor.

Runs as a separate process: python -m backend.app.realtime_worker
Maintains five-minute rolling order windows and emits flash-sale alerts when
the configurable event threshold is crossed. This is a lightweight Kafka consumer,
not an Apache Flink job.
"""
import json
import logging
import os
import signal
import time
from datetime import datetime, timezone
from kafka import KafkaConsumer
import redis
from .database import SessionLocal
from .models import Alert

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("pricepulse.worker")
KAFKA = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "pricepulse-events")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
WINDOW_SECONDS = int(os.getenv("REALTIME_WINDOW_SECONDS", "300"))
FLASH_THRESHOLD = int(os.getenv("FLASH_SALE_ORDER_THRESHOLD", "5"))
running = True

def stop(*_):
    global running
    running = False

signal.signal(signal.SIGINT, stop)
signal.signal(signal.SIGTERM, stop)

def main():
    client = redis.Redis.from_url(REDIS_URL, decode_responses=True)
    client.ping()
    consumer = KafkaConsumer(
        TOPIC, bootstrap_servers=KAFKA.split(","), auto_offset_reset="latest",
        enable_auto_commit=True, group_id="pricepulse-realtime-worker",
        value_deserializer=lambda raw: json.loads(raw.decode("utf-8")),
        consumer_timeout_ms=1000,
    )
    log.info("Realtime worker connected. topic=%s redis=%s", TOPIC, REDIS_URL)
    while running:
        try:
            for message in consumer:
                event = message.value
                event_type = event.get("event_type", "unknown")
                payload = event.get("payload", {})
                product_id = str(payload.get("product_id", "global"))
                now = time.time()
                pipe = client.pipeline()
                pipe.incr("pricepulse:events:processed")
                pipe.set("pricepulse:events:last", json.dumps({
                    "event_type": event_type,
                    "product_id": product_id,
                    "occurred_at": event.get("occurred_at"),
                    "processed_at": datetime.now(timezone.utc).isoformat(),
                }))
                pipe.lpush("pricepulse:events:recent", json.dumps(event))
                pipe.ltrim("pricepulse:events:recent", 0, 49)
                if event_type == "order.created":
                    key = f"pricepulse:orders:window:{product_id}"
                    member = f"{event.get('event_id')}:{now}"
                    pipe.zadd(key, {member: now})
                    pipe.zremrangebyscore(key, 0, now - WINDOW_SECONDS)
                    pipe.zcard(key)
                    results = pipe.execute()
                    count = int(results[-1])
                    client.expire(key, WINDOW_SECONDS * 2)
                    client.set(f"pricepulse:orders:count:{product_id}", count, ex=WINDOW_SECONDS * 2)
                    if count >= FLASH_THRESHOLD:
                        dedupe = f"pricepulse:flash:alerted:{product_id}"
                        if client.set(dedupe, "1", nx=True, ex=WINDOW_SECONDS):
                            db = SessionLocal()
                            try:
                                db.add(Alert(
                                    product_id=int(product_id),
                                    alert_type="realtime_flash_sale",
                                    severity="warning",
                                    message=f"Real-time demand spike: {count} orders for product #{product_id} in the last {WINDOW_SECONDS // 60} minutes."
                                ))
                                db.commit()
                            finally:
                                db.close()
                            client.incr("pricepulse:events:flash_alerts")
                            log.warning("Flash-sale threshold reached for product %s (%s orders)", product_id, count)
                else:
                    pipe.execute()
                log.info("Processed %s for product %s", event_type, product_id)
        except Exception:
            log.exception("Worker loop error; retrying in 3 seconds")
            time.sleep(3)
    consumer.close()
    log.info("Realtime worker stopped.")

if __name__ == "__main__":
    main()
