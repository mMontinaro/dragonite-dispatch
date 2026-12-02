
import asyncio

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from app.core.config import get_settings


async def check_database():
    engine = create_async_engine(
        get_settings().database_url,
        pool_pre_ping=True,
    )

    try:
        async with engine.connect() as connection:
            result = await connection.execute(
                text("SELECT current_database()")
            )
            database_name = result.scalar_one()

            result = await connection.execute(
                text("SELECT to_regclass('public.documents')")
            )
            documents_table = result.scalar_one()

            result = await connection.execute(
                text(
                    "SELECT EXISTS ("
                    "SELECT 1 FROM pg_extension "
                    "WHERE extname = 'vector'"
                    ")"
                )
            )
            vector_enabled = result.scalar_one()

            assert database_name == "dragonite_dispatch"
            assert documents_table == "documents"
            assert vector_enabled is True

    finally:
        await engine.dispose()


def test_database_integration():
    asyncio.run(check_database())
