from pydantic_settings import BaseSettings
from decouple import config
import json

topic = json.loads(config("KAFKA_TOPIC"))


class Settings(BaseSettings):
    KAFKA_BROKER_URL: str = config("KAFKA_BROKER_URL")
    UPDATE_SERVICE_URL: str = config("UPDATE_SERVICE_URL")
    KAFKA_TOPIC: dict = topic

settings = Settings()
