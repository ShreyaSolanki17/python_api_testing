import pytest
import requests

@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    session.headers.update({
        "Accept": "application/json"
    })

    yield session

    session.close()