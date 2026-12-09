"""Упражнение 4 (RabbitMQ): полный цикл DLQ с retry-with-backoff.

См. постановку задачи в ../README.md, раздел "Упражнение 4".

Нужно:
  1. Объявить основную очередь "payments_queue" с x-dead-letter-exchange,
     указывающим на отдельный DLX "payments_dlx", к которому привязана
     очередь "payments_dlq".
  2. Обернуть обработку декоратором retry_with_backoff (импортируется из
     02_examples/retry_with_backoff.py - путь уже подготовлен ниже).
  3. При исчерпании попыток (RetryExhaustedError) - nack(requeue=False),
     что при правильно настроенном DLX само переложит сообщение в DLQ.

Запуск: python consumer.py  (запустить до producer.py)
"""
from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

import pika
from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

# Путь до 02_examples/retry_with_backoff.py:
# .../03_exercises/04_dlq_retry/consumer.py -> .../02_examples/
sys.path.append(str(Path(__file__).resolve().parents[2] / "02_examples"))
# noqa: E402
from retry_with_backoff import (
    RetryExhaustedError,
    retry_with_backoff,
)

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s"
)
logger = logging.getLogger("ex4-consumer")

RABBITMQ_URL = "amqp://guest:guest@localhost:5672/"

MAIN_EXCHANGE = "payments_topic"
MAIN_QUEUE = "payments_queue"
ROUTING_KEY = "payments.charge"

DLX_EXCHANGE = "payments_dlx"
DLQ_QUEUE = "payments_dlq"


def declare_topology(channel: BlockingChannel) -> None:
    # TODO: объяви DLX_EXCHANGE (fanout, durable), DLQ_QUEUE (durable),
    # забинди DLQ_QUEUE к DLX_EXCHANGE.
    #
    # TODO: объяви MAIN_EXCHANGE (тот же тип, что в producer.py, durable).
    #
    # TODO: объяви MAIN_QUEUE (durable) с arguments={"x-dead-letter-exchange":
    # DLX_EXCHANGE}, забинди её к MAIN_EXCHANGE с ROUTING_KEY.
    raise NotImplementedError("объяви основную очередь + DLX/DLQ")


@retry_with_backoff(max_attempts=3, base_delay=1.0, max_delay=5.0)
def process_payment(payload: dict) -> None:
    """Отрицательная сумма невалидна - это систематическая ошибка, не временная,
    но с точки зрения этого упражнения важно, что мы всё равно даём обработчику
    несколько попыток (в реальности часть ошибок временные), и только после
    исчерпания попыток решаем, что сообщение "ядовитое"."""
    # TODO: подними ValueError, если payload["amount"] < 0.
    # Иначе - залогируй успешную обработку.
    raise NotImplementedError("реализуй валидацию суммы платежа")


def on_message(
    channel: BlockingChannel,
    method: Basic.Deliver,
    _properties: BasicProperties,
    body: bytes,
) -> None:
    payload = json.loads(body.decode("utf-8"))
    logger.info("получено: %s", payload)

    try:
        process_payment(payload)
    except RetryExhaustedError as exc:
        # TODO: залогируй, что сообщение уходит в DLQ, и вызови
        # channel.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
        raise NotImplementedError("отправь сообщение в DLQ через nack")

    # TODO: подтверди сообщение (manual ack) при успешной обработке.


def main() -> None:
    connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
    channel = connection.channel()
    declare_topology(channel)

    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=MAIN_QUEUE, on_message_callback=on_message)

    logger.info("ожидание сообщений в %s (Ctrl+C для выхода)", MAIN_QUEUE)
    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        channel.stop_consuming()
    finally:
        connection.close()


if __name__ == "__main__":
    main()
