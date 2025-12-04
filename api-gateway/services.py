import httpx
from fastapi import HTTPException
from typing import Any, Dict
from my_logger import logger



class UpdateServiceClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    async def create_task(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/request-access/",
                    json=task_data,
                    timeout=10.0
                )

                if response.status_code == 202:
                    return response.json()
                elif response.status_code == 400:
                    raise HTTPException(status_code=400, detail="Invalid task data")
                else:
                    raise HTTPException(
                        status_code=500,
                        detail=f"Update-service error: {response.status_code}"
                    )
        except httpx.RequestError as e:
            logger.error(f"Request failed to update-service: {e}")
            raise HTTPException(status_code=503, detail="Update-service unavailable")
        except Exception as e:
            logger.error(f"Unexpected error in create_task: {e}")
            raise HTTPException(status_code=500, detail="Internal service error")

    async def get_task_status(self, task_id: int) -> Dict[str, Any]:
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/requests/{task_id}/",
                    timeout=10.0
                )
                if response.status_code == 200:
                    return response.json()
                elif response.status_code == 404:
                    raise HTTPException(status_code=404, detail="Task not found")
                else:
                    raise HTTPException(
                        status_code=500,
                        detail=f"Update-service error: {response.status_code}"
                    )
        except httpx.RequestError as e:
            logger.error(f"Request failed to update-service: {e}")
            raise HTTPException(status_code=503, detail="Update-service unavailable")
        except Exception as e:
            logger.error(f"Unexpected error in get_task_status: {e}")
            raise HTTPException(status_code=500, detail="Internal service error")
