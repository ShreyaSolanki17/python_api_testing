
"""Tests for API GET requests."""

import pytest

BASE_URL = "https://reqres.in/api"


def test_get_users(api_session):
    """Verify that the users list is returned correctly."""

    response = api_session.get(
        f"{BASE_URL}/users?page=2",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert "data" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) > 0

    for user in data["data"]:
        assert isinstance(user["id"], int)
        assert isinstance(user["first_name"], str)
        assert user["first_name"] != ""
        assert isinstance(user["email"], str)
        assert user["email"].endswith("@reqres.in")


def test_get_single_user(api_session):
    """Verify individual user details and response structure."""

    response = api_session.get(
        f"{BASE_URL}/users/2",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert "data" in data

    user = data["data"]

    assert isinstance(user, dict)

    assert user["id"] == 2
    assert user["first_name"] == "Janet"

    assert isinstance(user["email"], str)
    assert user["email"].endswith("@reqres.in")

    assert isinstance(user["last_name"], str)
    assert isinstance(user["avatar"], str)


def test_get_single_user_not_found(api_session):
    """Verify response for a nonexistent user."""

    response = api_session.get(
        f"{BASE_URL}/users/999",
        timeout=10
    )

    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.parametrize(
    "user_id, expected_status",
    [
        (1, 200),
        (2, 200),
        (3, 200),
        (4, 200),
        (5, 200),
        (999, 404),
        (1000, 404)
    ]
)
def test_user_status_code(api_session, user_id, expected_status):
    """Verify status codes for valid and invalid user IDs."""

    response = api_session.get(
        f"{BASE_URL}/users/{user_id}",
        timeout=10
    )

    assert response.status_code == expected_status
    
