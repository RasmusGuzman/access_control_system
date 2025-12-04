import json
import httpx
from fastapi import APIRouter, Depends, HTTPException
from starlette.responses import Response
from schemas import AccessRequestSchema, NotificationResponse
from fastapi.responses import JSONResponse
from kafka_producer import KafkaProducer
from settings import settings
from my_logger import logger
from services import UpdateServiceClient

router = APIRouter()
producer = KafkaProducer()

KAFKA_TOPIC = settings.KAFKA_TOPIC
UPDATE_SERVICE_URL = settings.UPDATE_SERVICE_URL

update_service = UpdateServiceClient(base_url=settings.UPDATE_SERVICE_URL)


@router.post("/request-access/", status_code=202)
async def request_access(request: AccessRequestSchema):
    try:
        task_response = await update_service.create_task(request.dict())

        message = {
            "request_id": request.request_id,
            "group": request.group,
            "user_id": request.user_id,
            "requested_rights": request.requested_rights
        }

        try:
            await producer.send_message(KAFKA_TOPIC["validation"], message)

            logger.info(f"Task {request.request_id} sent to Kafka for validation")
        except Exception as e:
            logger.error(f"Kafka send failed: {e}")
        return {
            "message": "Запрос отправлен на обработку",
            "request_id": request.request_id
        }
    except Exception as e:
        logger.error(f"Error submitting task: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/notifications/{request_id}", response_model=NotificationResponse)
async def get_notifications(request_id: int):
    try:
        status = await update_service.get_task_status(request_id)
        return status
    except Exception as e:
        logger.error(f"Error fetching task status: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch status")

