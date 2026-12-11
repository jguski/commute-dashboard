from fastapi.testclient import TestClient
import pytest

from app.main import app
from app.settings import _reset_backend_settings_for_tests


client = TestClient(app)


@pytest.fixture(autouse=True)
def _clear_auth_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BACKEND_BASIC_AUTH_USERNAME", raising=False)
    monkeypatch.delenv("BACKEND_BASIC_AUTH_PASSWORD", raising=False)
    _reset_backend_settings_for_tests()


def test_hello_endpoint() -> None:
    response = client.get("/api/hello")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}
