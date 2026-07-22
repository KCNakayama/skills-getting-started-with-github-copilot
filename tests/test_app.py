from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_signup_and_unregister_workflow():
    activity_name = "Chess Club"
    email = "student@example.com"

    response = client.post(f"/activities/{activity_name}/signup?email={email}")
    assert response.status_code == 200

    response = client.delete(f"/activities/{activity_name}/signup?email={email}")
    assert response.status_code == 200

    response = client.get("/activities")
    activities = response.json()
    assert email not in activities[activity_name]["participants"]
