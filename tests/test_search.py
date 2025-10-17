import re
import pytest

def extract_query_from_title(title: str) -> str:
    # Берём первое "сильное" слово из title (буквы/цифры >= 3 символов)
    for word in re.findall(r"[A-Za-z0-9]+", title):
        if len(word) >= 3:
            return word
    return title.split()[0] if title.split() else "Pro"

@pytest.mark.parametrize("index", [0,1,2,3,4])
def test_search_for_five_products(http, base_url, index):
    # Берём первые 5 продуктов и для каждого делаем запрос /products/search?q=<слово из title>
    r = http.get(f"{base_url}/products?limit=5")
    r.raise_for_status()
    products = r.json().get("products", [])
    assert len(products) >= 5, "Не удалось получить минимум 5 продуктов"

    product = products[index]
    query = extract_query_from_title(product.get("title", ""))
    sr = http.get(f"{base_url}/products/search", params={"q": query})
    sr.raise_for_status()
    results = sr.json().get("products", [])
    assert results, f"Поиск по '{query}' ничего не вернул"
    # Проверяем, что среди результатов есть исходный продукт по id или что-то из названия совпало
    if not any(p.get("id") == product.get("id") for p in results):
        # fallback: хотя бы одно совпадение по части title
        assert any(product.get("title","").split()[0] in p.get("title","") for p in results), \
            f"В поиске по '{query}' не нашли исходный продукт id={product.get('id')}"
