
from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from app.main import app
from app.db.session import get_db


client = TestClient(app)


def test_liveness():
    response = client.get("/api/v1/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_when_database_unavailable():
    class FailingSession:
        async def execute(self, statement):
            raise SQLAlchemyError("Simulated database failure")

    async def override_get_db():
        yield FailingSession()

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/api/v1/health/ready")

        assert response.status_code == 503
        assert response.json() == {
            "detail": "Database unavailable"
        }

    finally:
        app.dependency_overrides.pop(get_db, None)
