from pydantic_settings import BaseSettings
from typing import Any, Dict
from decouple import config
import json

topic = json.loads(config("KAFKA_TOPIC"))

class Settings(BaseSettings):
    KAFKA_BROKER_URL: str = config("KAFKA_BROKER_URL")
    UPDATE_SERVICE_URL: str = config("UPDATE_SERVICE_URL")
    KAFKA_TOPIC: Dict[str, Any] = topic

settings = Settings()
