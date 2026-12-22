"""Tests for API PATCH requests."""

import requests

BASE_URL = "https://reqres.in/api"


def test_partial_update_user():

    payload = {
        "job": "Automation Test Engineer"
    }

    response = requests.patch(
        f"{BASE_URL}/users/2",
        json=payload,
        timeout=10
    )

    # Validate status code
    assert response.status_code == 200

    data = response.json()

    # Validate the updated field
    assert data["job"] == payload["job"]

    # Validate response structure
    assert "job" in data
    assert "updatedAt" in data

    # Validate update timestamp
    assert isinstance(data["updatedAt"], str)
    assert data["updatedAt"] != ""


def test_partial_update_user_name():

    payload = {
        "name": "Shreya"
    }

    response = requests.patch(
        f"{BASE_URL}/users/2",
        json=payload,
        timeout=10
    )

    # Validate status code
    assert response.status_code == 200

    data = response.json()

    # Validate the updated field
    assert data["name"] == payload["name"]

    # Validate update timestamp
    assert "updatedAt" in data
    assert isinstance(data["updatedAt"], str)
    assert data["updatedAt"] != ""
