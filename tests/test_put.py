"""Tests for API PUT requests."""

from config import BASE_URL

from test_data.put_data import UPDATE_USER_PAYLOAD


def test_update_user(api_session):

    response = api_session.put(
        f"{BASE_URL}/users/2",
        json=UPDATE_USER_PAYLOAD,
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    # Validate updated fields
    assert data["name"] == UPDATE_USER_PAYLOAD["name"]
    assert data["job"] == UPDATE_USER_PAYLOAD["job"]

    # Validate response structure
    assert "updatedAt" in data

    # Validate update timestamp
    assert isinstance(data["updatedAt"], str)
    assert data["updatedAt"] != ""