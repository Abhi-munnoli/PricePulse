import json
import logging
import os
import uuid
from datetime import datetime, timezone

log = logging.getLogger("pricepulse.events")
BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "pricepulse-events")
_producer = None

def publish_event(event_type: str, payload: dict) -> bool:
    """Publish a compact domain event to Kafka; return False if broker is unavailable."""
    global _producer
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": event_type,
        "occurred_at": datetime.now(timezone.utc).isoformat(),
        "payload": payload,
    }
    try:
        if _producer is None:
            from kafka import KafkaProducer
            _producer = KafkaProducer(
                bootstrap_servers=BOOTSTRAP.split(","),
                value_serializer=lambda value: json.dumps(value, default=str).encode("utf-8"),
                key_serializer=lambda value: value.encode("utf-8") if value else None,
                acks="all",
                retries=3,
                request_timeout_ms=3000,
                max_block_ms=3000,
            )
        _producer.send(TOPIC, key=str(payload.get("product_id", "global")), value=event)
        _producer.flush(timeout=3)
        return True
    except Exception as exc:
        log.warning("Kafka event publish unavailable (%s): %s", event_type, exc)
        _producer = None
        return False
