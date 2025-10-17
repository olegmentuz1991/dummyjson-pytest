def test_users_contains_emily(http, base_url):
    # Проверяем, что среди первых 30 пользователей есть Emily с указанным email.
    r = http.get(f"{base_url}/users")
    r.raise_for_status()
    users = r.json().get("users", [])
    assert users, "Пустой список пользователей"
    target_email = "emily.johnson@x.dummyjson.com"
    assert any(u.get("email") == target_email for u in users), f"Не нашли пользователя с email {target_email}"
