def test_login_and_me(http, base_url, credentials, auth_headers):
    # Уже получили токен в фикстуре; теперь проверяем /auth/me
    r = http.get(f"{base_url}/auth/me", headers=auth_headers)
    r.raise_for_status()
    me = r.json()
    assert me.get("username") == credentials["username"]
    assert me.get("email") == "emily.johnson@x.dummyjson.com"
