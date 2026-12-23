"""Tests for API PATCH requests."""

from config import BASE_URL

from test_data.patch_data import (
    PARTIAL_UPDATE_JOB_PAYLOAD,
    PARTIAL_UPDATE_NAME_PAYLOAD
)


def test_partial_update_user(api_session):

    response = api_session.patch(
        f"{BASE_URL}/users/2",
        json=PARTIAL_UPDATE_JOB_PAYLOAD,
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    # Validate updated field
    assert data["job"] == PARTIAL_UPDATE_JOB_PAYLOAD["job"]

    # Validate response structure
    assert "job" in data
    assert "updatedAt" in data

    # Validate update timestamp
    assert isinstance(data["updatedAt"], str)
    assert data["updatedAt"] != ""


def test_partial_update_user_name(api_session):

    response = api_session.patch(
        f"{BASE_URL}/users/2",
        json=PARTIAL_UPDATE_NAME_PAYLOAD,
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    # Validate updated field
    assert data["name"] == PARTIAL_UPDATE_NAME_PAYLOAD["name"]

    # Validate update timestamp
    assert "updatedAt" in data
    assert isinstance(data["updatedAt"], str)
    assert data["updatedAt"] != ""