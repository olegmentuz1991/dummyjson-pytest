import os
import pytest
import requests

BASE_URL = os.getenv("DUMMYJSON_BASE_URL", "https://dummyjson.com")

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL.rstrip("/")

@pytest.fixture(scope="session")
def http():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s

@pytest.fixture(scope="session")
def credentials():
    # См. https://dummyjson.com/docs/auth
    return {"username": "emilys", "password": "emilyspass"}

@pytest.fixture(scope="session")
def access_token(http, base_url, credentials):
    resp = http.post(f"{base_url}/auth/login", json=credentials)
    resp.raise_for_status()
    data = resp.json()
    token = data.get("accessToken") or data.get("token") or data.get("access_token")
    assert token, "Не получили access token из /auth/login"
    return token

@pytest.fixture(scope="session")
def auth_headers(access_token):
    return {"Authorization": f"Bearer {access_token}"}
