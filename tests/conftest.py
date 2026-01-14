"""
Pytest Configuration and Fixtures
"""
import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    """
    Test client fixture
    """
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def auth_headers():
    """
    Authenticated request headers fixture
    """
    # TODO: Generate real JWT token
    return {"Authorization": "Bearer fake-token"}
