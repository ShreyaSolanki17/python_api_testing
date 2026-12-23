
"""Tests for API DELETE requests."""

from config import BASE_URL


def test_delete_user(api_session):

    response = api_session.delete(
        f"{BASE_URL}/users/2",
        timeout=10
    )

    # Validate status code
    assert response.status_code == 204

    # Validate empty response body
    assert response.text == ""


def test_delete_another_user(api_session):

    response = api_session.delete(
        f"{BASE_URL}/users/5",
        timeout=10
    )

    # Validate status code
    assert response.status_code == 204

    # Validate empty response body
    assert response.text == ""
