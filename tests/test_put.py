
"""Tests for API PUT requests."""

BASE_URL = "https://reqres.in/api"


def test_update_user(api_session):

    payload = {
        "name": "XYZ",
        "job": "Senior QA Engineer"
    }

    response = api_session.put(
        f"{BASE_URL}/users/2",
        json=payload,
        timeout=10
    )

    # Validate status code
    assert response.status_code == 200

    data = response.json()

    # Validate updated values
    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]

    # Validate update timestamp
    assert "updatedAt" in data
    assert isinstance(data["updatedAt"], str)
    assert data["updatedAt"] != ""
