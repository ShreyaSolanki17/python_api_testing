
"""Tests for API POST requests."""

import requests
import pytest

BASE_URL = "https://reqres.in/api"


# Positive test: Create a user
def test_create_user():

    payload = {
        "name": "Shreya",
        "job": "QA Engineer"
    }

    response = requests.post(
        f"{BASE_URL}/users",
        json=payload,
        timeout=10
    )

    # Validate status code
    assert response.status_code == 201

    data = response.json()

    # Validate response body
    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]

    # Validate generated ID
    assert "id" in data
    assert isinstance(data["id"], str)
    assert data["id"] != ""

    # Validate creation timestamp
    assert "createdAt" in data
    assert isinstance(data["createdAt"], str)
    assert data["createdAt"] != ""


# Negative / exploratory test cases:
# These are not permanent regression tests until the API's
# expected validation behavior is confirmed.
@pytest.mark.parametrize(
    "payload",
    [
        {"job": "QA Engineer"},
        {"name": "Shreya"},
        {}
    ],
    ids=[
        "missing_name",
        "missing_job",
        "empty_payload"
    ]
)
def test_create_user_incomplete_payload(payload):

    response = requests.post(
        f"{BASE_URL}/users",
        json=payload,
        timeout=10
    )

    # Record the observed behavior for investigation.
    assert response.status_code in [201, 400, 422]
