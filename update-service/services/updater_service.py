from database.postgresql_connector import db_connector
from database.db_config import DBConfig


async def handle_update_request(task_id: str, user_id: str, requested_access: dict) -> bool:
    success = await db_connector.update_user_rights(user_id, requested_access)
    return success
