
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db


router = APIRouter(prefix="/api/v1/health", tags=["Health"])


@router.get("/live")
async def liveness():
    return {"status": "ok"}


@router.get("/ready")
async def readiness(
    db: AsyncSession = Depends(get_db),
):
    try:
        # Verify database connectivity.
        await db.execute(text("SELECT 1"))

        # Verify pgvector is enabled.
        result = await db.execute(
            text(
                "SELECT EXISTS ("
                "SELECT 1 FROM pg_extension "
                "WHERE extname = 'vector'"
                ")"
            )
        )

        vector_enabled = result.scalar_one()

        if not vector_enabled:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="pgvector extension unavailable",
            )

        return {
            "status": "ok",
            "database": "ready",
            "pgvector": "ready",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from None
