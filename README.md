# DummyJSON API Tests (Pytest)

Набор базовых e2e‑тестов для сервиса https://dummyjson.com/docs

## Что проверяется
1. Есть хотя бы один пользователь с email `emily.johnson@x.dummyjson.com` (`GET /users`).
2. Логин и авторизация: `POST /auth/login` → `GET /auth/me` (JWT в `Authorization: Bearer`).
3. В `GET /products` пришло минимум 5 продуктов, и у каждого есть `price`, `title`, `description`.
4. Поиск по продуктам (`GET /products/search?q=...`) параметризованно для 5 разных продуктов.
5. CI: GitHub Actions, ежедневный запуск по расписанию, а также на push/PR.

## Запуск локально
```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

## Примечания
- Используются тестовые учётные данные из документации DummyJSON: `username=emilys`, `password=emilyspass`.
- Сеть должна быть доступна, так как тесты ходят в публичное API.
