"""Задача 12.9. Порівняння цін двох магазинів (словники "товар -> ціна").

Структура даних: словник "товар -> ціна" для кожного магазину.
Обґрунтування: перевірка "товар є в іншому магазині" через "in" по словнику - O(1) в середньому
(по списку пар було б O(m)); ціна дістається за ключем без пошуку.
Складність: O(n + m) за часом і пам'яті (n, m - кількість товарів у магазинах).
Порядок результатів - за порядком товарів у відповідному словнику.
Запуск: python 12.9.py  (виконує assert-тести й показує результат)
"""

# Тестові дані з умови
TEXT = "алгоритм це послідовність дій алгоритм має бути скінченним"
A = [3, 1, 4, 1, 5, 9, 2, 6, 5]
B = [1, 5, 7, 9, 11]
STUDENTS = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]


def compare_prices(shop1, shop2):
    """Порівнює асортимент і ціни двох магазинів.

    Параметри:
        shop1 (dict[str, float]): ціни першого магазину "товар -> ціна".
        shop2 (dict[str, float]): ціни другого магазину.

    Повертає:
        dict: ключі "common" (list спільних товарів), "cheapest" (dict "спільний товар -> найменша
            ціна"), "only1" (list товарів лише першого магазину), "only2" (list лише другого).
    """
    common = [item for item in shop1 if item in shop2]
    cheapest = {item: min(shop1[item], shop2[item]) for item in common}
    only1 = [item for item in shop1 if item not in shop2]
    only2 = [item for item in shop2 if item not in shop1]
    return {"common": common, "cheapest": cheapest, "only1": only1, "only2": only2}


def format_report(result):
    """Перетворює результат compare_prices на рядок-звіт.

    Параметри:
        result (dict): значення, повернене compare_prices.

    Повертає:
        str: рядок "спільні: ...; лише в 1: ...; лише в 2: ..." (порожній перелік - "немає").
    """
    if result["common"]:
        common = ", ".join(f"{item} (найдешевше {result['cheapest'][item]})" for item in result["common"])
    else:
        common = "немає"
    only1 = ", ".join(result["only1"]) if result["only1"] else "немає"
    only2 = ", ".join(result["only2"]) if result["only2"] else "немає"
    return f"спільні: {common}; лише в 1: {only1}; лише в 2: {only2}"


def run_tests():
    r = compare_prices({"хліб": 25, "молоко": 30}, {"хліб": 23, "сир": 90})
    assert r == {"common": ["хліб"], "cheapest": {"хліб": 23}, "only1": ["молоко"], "only2": ["сир"]}
    assert format_report(r) == "спільні: хліб (найдешевше 23); лише в 1: молоко; лише в 2: сир"
    # немає спільних
    r = compare_prices({"а": 1}, {"б": 2})
    assert r["common"] == [] and r["cheapest"] == {} and r["only1"] == ["а"] and r["only2"] == ["б"]
    assert format_report(r) == "спільні: немає; лише в 1: а; лише в 2: б"
    # однакові асортименти, різні ціни; рівні ціни; дробові ціни
    r = compare_prices({"хліб": 25, "сир": 80, "чай": 12.5}, {"сир": 85, "хліб": 25, "чай": 12.5})
    assert r["common"] == ["хліб", "сир", "чай"]
    assert r["cheapest"] == {"хліб": 25, "сир": 80, "чай": 12.5}
    assert r["only1"] == [] and r["only2"] == []
    # порожні словники
    assert compare_prices({}, {}) == {"common": [], "cheapest": {}, "only1": [], "only2": []}
    assert compare_prices({"а": 1}, {})["only1"] == ["а"]
    assert format_report(compare_prices({}, {})) == "спільні: немає; лише в 1: немає; лише в 2: немає"


if __name__ == "__main__":
    run_tests()

    shop1 = {"хліб": 25, "молоко": 30}
    shop2 = {"хліб": 23, "сир": 90}
    print(f"{shop1} + {shop2}")
    print(format_report(compare_prices(shop1, shop2)))

    print()
    print(__doc__.strip())
