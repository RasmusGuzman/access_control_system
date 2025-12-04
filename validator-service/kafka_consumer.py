import asyncio
import json
from aiokafka import AIOKafkaConsumer, TopicPartition
from typing import Callable, Awaitable


from my_logger import logger
from services import UpdateServiceClient
from settings import settings

KAFKA_BROKER_URL = settings.KAFKA_BROKER_URL
UPDATE_SERVICE_URL = settings.UPDATE_SERVICE_URL
KAFKA_TOPIC = settings.KAFKA_TOPIC["validation"]
KAFKA_CONSUMER_GROUP_ID = settings.KAFKA_CONSUMER_GROUP_ID



class KafkaConsumer:
    def __init__(
            self,
            topic: str,
            bootstrap_servers: str | None = None,
            group_id: str = KAFKA_CONSUMER_GROUP_ID,
            auto_offset_reset: str = "earliest",
            update_service_client: UpdateServiceClient = UpdateServiceClient(base_url=UPDATE_SERVICE_URL)
    ):
        self.topic = topic or KAFKA_TOPIC
        self.bootstrap_servers = bootstrap_servers or KAFKA_BROKER_URL
        self.group_id = group_id
        self.auto_offset_reset = auto_offset_reset
        self.update_service_client = update_service_client
        self._consumer: AIOKafkaConsumer | None = None


    async def start(self):
        self._consumer = AIOKafkaConsumer(
            self.topic,
            bootstrap_servers=self.bootstrap_servers,
            group_id=self.group_id,
            auto_offset_reset=self.auto_offset_reset,
            enable_auto_commit=False,
            value_deserializer=lambda x: json.loads(x.decode('utf-8'))
        )
        try:
            await asyncio.wait_for(self._consumer.start(), timeout=30.0)
        except asyncio.TimeoutError:
            raise ConnectionError("Kafka consumer failed to start within 30 seconds")
        logger.info(f"Consumer started for topic: {self.topic}")

    async def stop(self):
        if self._consumer:
            await self._consumer.stop()
            self._consumer = None
            logger.info("Consumer stopped")

    async def consume(self, validate_func: Callable):
        if not self._consumer:
            raise RuntimeError("Consumer not started. Call start() first.")

        try:
            print("А может ошибка здесь?")
            async for message in self._consumer:
                logger.debug("Starting consumer iteration...")
                logger.debug(f"Consumer state: {self._consumer}")

                try:
                    decoded_message = message.value
                    request_id = decoded_message["request_id"]
                    user_id = decoded_message["user_id"]
                    group = decoded_message["group"]
                    requested_rights = decoded_message["requested_rights"]

                    logger.info(f"Validating task {request_id} for user {user_id}")
                    is_valid = validate_func(group, requested_rights)

                    notification = {
                        "request_id": request_id,
                        "group": group,
                        "is_valid": True if is_valid else False,
                        "reason": "" if is_valid else "permission conflict"
                    }

                    await self.update_service_client.send_notification(notification)

                    tp = TopicPartition(message.topic, message.partition)
                    await self._consumer.commit({tp: message.offset + 1})
                    logger.info(f"Task {request_id} processed. Notification sent.")

                except Exception as e:
                    print(message)
                    logger.error(f"Error processing request: {e}. Skipping...")
                    tp = TopicPartition(message.topic, message.partition)
                    await self._consumer.commit({tp: message.offset + 1})
                    continue

        except asyncio.CancelledError:
            logger.info("Consumer was cancelled. Stopping gracefully...")
            raise
        except Exception as e:
            logger.error(f"Consumer error: {e}")
            raise

