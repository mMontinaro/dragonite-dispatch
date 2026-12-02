import pytest
from sqlalchemy import text

from app.db.session import engine


@pytest.mark.asyncio
async def test_database_migrated() -> None:
    async with engine.connect() as connection:
        migration = await connection.scalar(text("SELECT version_num FROM alembic_version"))
        extension = await connection.scalar(
            text("SELECT extversion FROM pg_extension WHERE extname = 'vector'")
        )
    assert migration == "0001_enable_pgvector"
    assert extension is not None
