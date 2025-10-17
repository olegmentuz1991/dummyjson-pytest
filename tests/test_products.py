def test_products_basic(http, base_url):
    # Проверяем, что в /products пришло минимум 5 продуктов и у каждого есть ключевые поля.
    r = http.get(f"{base_url}/products")
    r.raise_for_status()
    data = r.json()
    products = data.get("products", [])
    assert len(products) >= 5, f"Ожидали минимум 5 продуктов, получили {len(products)}"

    for p in products:
        assert "price" in p and isinstance(p["price"], (int, float)), f"Нет/невалидная цена у продукта id={p.get('id')}"
        assert p.get("title"), f"Нет title у продукта id={p.get('id')}"
        assert p.get("description"), f"Нет description у продукта id={p.get('id')}"
