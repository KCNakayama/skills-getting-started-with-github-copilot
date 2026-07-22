import pytest
from fastapi.testclient import TestClient

from src.app import app


@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client


def test_signup_and_unregister_workflow(client):
    # Arrange
    activity_name = "Chess Club"
    email = "student@example.com"

    # Act
    signup_response = client.post(f"/activities/{activity_name}/signup?email={email}")
    unregister_response = client.delete(f"/activities/{activity_name}/signup?email={email}")
    activities_response = client.get("/activities")

    # Assert
    assert signup_response.status_code == 200
    assert unregister_response.status_code == 200

    activities = activities_response.json()
    assert email not in activities[activity_name]["participants"]
