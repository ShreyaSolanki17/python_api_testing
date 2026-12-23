"""Tests for API POST requests."""

import pytest
from config import BASE_URL

from test_data.post_data import (
    CREATE_USER_PAYLOAD,
    INCOMPLETE_USER_PAYLOADS,
    INCOMPLETE_USER_PAYLOAD_IDS
)


def test_create_user(api_session):

    response = api_session.post(
        f"{BASE_URL}/users",
        json=CREATE_USER_PAYLOAD,
        timeout=10
    )

    assert response.status_code == 201

    data = response.json()

    # Validate response body
    assert data["name"] == CREATE_USER_PAYLOAD["name"]
    assert data["job"] == CREATE_USER_PAYLOAD["job"]

    # Validate generated ID
    assert "id" in data
    assert isinstance(data["id"], str)
    assert data["id"] != ""

    # Validate creation timestamp
    assert "createdAt" in data
    assert isinstance(data["createdAt"], str)
    assert data["createdAt"] != ""


@pytest.mark.parametrize(
    "payload",
    INCOMPLETE_USER_PAYLOADS,
    ids=INCOMPLETE_USER_PAYLOAD_IDS
)
def test_create_user_incomplete_payload(api_session, payload):

    response = api_session.post(
        f"{BASE_URL}/users",
        json=payload,
        timeout=10
    )

    # Record observed behavior for investigation
    assert response.status_code in [201, 400, 422]