from aiokafka import AIOKafkaProducer
import json
from settings import settings
from my_logger import logger
from tenacity import retry, stop_after_attempt, wait_fixed


KAFKA_BROKER_URL = settings.KAFKA_BROKER_URL

@retry(stop=stop_after_attempt(5), wait=wait_fixed(10))
class KafkaProducer:
    def __init__(self):
        self.producer = None

    async def start(self):
        if not self.producer:
            self.producer = AIOKafkaProducer(
                bootstrap_servers=KAFKA_BROKER_URL,
                value_serializer=lambda x: json.dumps(x).encode("utf-8")
            )
            await self.producer.start()
            logger.info("Kafka producer started")

    async def send_message(self, topic: str, message: dict):
        if not self.producer:
            await self.start()
        try:
            await self.producer.send_and_wait(topic, message)
            logger.info(f"Message sent to {topic}: {message}")
        except Exception as e:
            logger.error(f"Failed to send message to {topic}: {e}")
            raise

    async def stop(self):
        if self.producer:
            await self.producer.stop()
            self.producer = None
            logger.info("Kafka producer stopped")
