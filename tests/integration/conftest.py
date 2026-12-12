import pytest
from fastapi.testclient import TestClient

from rag_eval.api.main import app


@pytest.fixture(scope="module")
def api_client():
    return TestClient(app)
