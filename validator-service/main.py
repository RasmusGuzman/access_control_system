import asyncio
from kafka_consumer import KafkaConsumer
from settings import settings
from utils import check_rights


topic = settings.KAFKA_TOPIC["validation"]

consumer = KafkaConsumer(topic)

async def main():
    await consumer.start()
    await consumer.consume(validate_func=check_rights)

if __name__ == "__main__":
    asyncio.run(main())
