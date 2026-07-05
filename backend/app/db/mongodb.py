from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

# Collections created for the platform (per the system architecture)
INITIAL_COLLECTIONS = [
    "users",
    "sessions",
    "datasets",
    "chats",
    "analyses",
    "predictions",
    "reports",
    "logs",
    "alerts",
]


class Database:
    client: AsyncIOMotorClient | None = None
    db = None


db_instance = Database()


async def connect_to_mongo():
    db_instance.client = AsyncIOMotorClient(settings.mongodb_uri)
    db_instance.db = db_instance.client[settings.mongodb_db_name]

    # Ensure initial collections exist (no-op if they already do)
    existing = await db_instance.db.list_collection_names()
    for name in INITIAL_COLLECTIONS:
        if name not in existing:
            await db_instance.db.create_collection(name)


async def close_mongo_connection():
    if db_instance.client:
        db_instance.client.close()


def get_db():
    return db_instance.db
