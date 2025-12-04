from database.postgresql_connector import PostgresConnector
from database.db_config import DBConfig

BASE_URL = DBConfig().full_url

db_connector = PostgresConnector(BASE_URL)

async def handle_update_request(task_id: str, user_id: str, requested_access: dict) -> bool:
    try:
        success = await db_connector.update_user_rights(user_id, requested_access)
        return success
    except Exception as e:
        print(f"Error in handle_update_request for task {task_id}: {e}")
        return False
