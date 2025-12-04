import json

from pydantic_settings import BaseSettings
from decouple import config

topic = json.loads(config("KAFKA_TOPIC"))
rights = json.loads(config("GROUP_RIGHTS"))

class Settings(BaseSettings):
    KAFKA_BROKER_URL: str = config("KAFKA_BROKER_URL")
    UPDATE_SERVICE_URL: str = config("UPDATE_SERVICE_URL")
    KAFKA_TOPIC: dict = topic
    GROUP_RIGHTS: dict = rights
    KAFKA_CONSUMER_GROUP_ID: str = config("KAFKA_CONSUMER_GROUP_ID")


settings = Settings()
print(settings.dict())