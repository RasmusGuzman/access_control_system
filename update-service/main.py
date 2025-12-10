import uvicorn

from fastapi import FastAPI

from middleware.error_handler import exception_middleware
from database.postgresql_connector import db_connector
from api_routers.routers import router
from logger.get_logger import logger

app = FastAPI(
    title="Access Management API",
    description="API для управления запросами на доступ к ресурсам",
    version="1.0.0"
)

app.middleware("http")(exception_middleware)

@app.on_event("startup")
async def startup_event():
    try:
        logger.info("Проверяем подключение к БД...")
        if not await db_connector.check_db_connection():
            raise ConnectionError("Не удалось подключиться к БД при старте")

        logger.info("Инициализируем схему БД...")
        await db_connector.init_db()

        logger.info("Приложение успешно запущено")
    except Exception as e:
        logger.critical(f"❌ Критическая ошибка при старте: {type(e).__name__}: {e}")


app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)