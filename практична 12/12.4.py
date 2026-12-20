"""Задача 12.4. Спільні елементи, різниці та об'єднання двох списків.

Структура даних: множини (set) - природна модель "набору різних елементів" з готовими
операціями перетину (&), різниці (-) та об'єднання (|).
Обґрунтування: порівняння двох списків вкладеними циклами коштує O(n*m); перетворення на множини
та операції над ними - O(n + m) в середньому.
Складність: O(n + m) за часом і пам'яті (n, m - довжини списків). Повтори й порядок ігноруються.
Запуск: python 12.4.py  (виконує assert-тести й показує результат)
"""

# Тестові дані з умови
TEXT = "алгоритм це послідовність дій алгоритм має бути скінченним"
A = [3, 1, 4, 1, 5, 9, 2, 6, 5]
B = [1, 5, 7, 9, 11]
STUDENTS = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]


def format_set(s):
    """Повертає множину як рядок з відсортованими елементами, наприклад "{1, 3, 4}".

    Параметри:
        s (set): множина порівнюваних елементів.

    Повертає:
        str: рядок виду "{...}" (для порожньої множини - "set()").
    """
    if not s:
        return "set()"
    return "{" + ", ".join(str(x) for x in sorted(s)) + "}"


def set_operations(a, b):
    """Обчислює теоретико-множинні операції над елементами двох списків.

    Параметри:
        a (list): перший список хешованих елементів.
        b (list): другий список хешованих елементів.

    Повертає:
        dict[str, set]: ключі "common" (a & b), "only_a" (a - b), "only_b" (b - a), "union" (a | b).
    """
    sa = set(a)
    sb = set(b)
    return {"common": sa & sb, "only_a": sa - sb, "only_b": sb - sa, "union": sa | sb}


def run_tests():
    r = set_operations(A, B)
    assert r["common"] == {1, 5, 9}
    assert r["only_a"] == {2, 3, 4, 6}
    assert r["only_b"] == {7, 11}
    assert r["union"] == {1, 2, 3, 4, 5, 6, 7, 9, 11}
    # інваріанти: частини не перетинаються й разом дають об'єднання
    assert len(r["union"]) == len(r["common"]) + len(r["only_a"]) + len(r["only_b"])
    assert r["union"] == r["common"] | r["only_a"] | r["only_b"]
    e = set_operations([], B)
    assert e["common"] == set() and e["only_a"] == set() and e["only_b"] == {1, 5, 7, 9, 11}
    s = set_operations([1, 2], [2, 1, 1])
    assert s["only_a"] == set() and s["only_b"] == set() and s["common"] == {1, 2}
    assert set_operations([], [])["union"] == set()


if __name__ == "__main__":
    run_tests()

    r = set_operations(A, B)
    print(f"a & b = {format_set(r['common'])}")
    print(f"a - b = {format_set(r['only_a'])}")
    print(f"b - a = {format_set(r['only_b'])}")
    print(f"a | b = {format_set(r['union'])}")

    print()
    print(__doc__.strip())
