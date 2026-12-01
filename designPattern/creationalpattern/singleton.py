"""
When to use: When you need exactly one instance of a class to coordinate actions across the system, 
such as a database connection pool, caching service, or configuration manager.
"""

# sample code

class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
            # Initialize connection (e.g., asyncpg pool) here
        return cls._instance

# Both variables point to the same memory address
db1 = DatabaseConnection()
db2 = DatabaseConnection()


# configurations code 
import asyncpg


class DatabaseManager:
    _pool: asyncpg.Pool | None = None

    @classmethod
    async def connect(cls, dsn: str):
        """Creates the singleton pool instance."""
        if cls._pool is None:
            # Configure pool size based on your GCP VM specs
            cls._pool = await asyncpg.create_pool(
                dsn=dsn,
                min_size=10,
                max_size=50
            )
            print("Database pool created.")

    @classmethod
    async def disconnect(cls):
        """Closes the pool gracefully on shutdown."""
        if cls._pool is not None:
            await cls._pool.close()
            print("Database pool closed.")

    @classmethod
    def get_pool(cls) -> asyncpg.Pool:
        """Returns the active pool instance."""
        if cls._pool is None:
            raise RuntimeError("Database pool is not initialized.")
        return cls._pool

# Dependency function to inject into FastAPI routes/repositories
async def get_db_connection():
    pool = DatabaseManager.get_pool()
    async with pool.acquire() as connection:
        yield connection