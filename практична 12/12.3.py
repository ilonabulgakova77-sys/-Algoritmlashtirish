"""Задача 12.3. Унікальні елементи списку: через set і зі збереженням порядку.

Структура даних: множина (set) для перевірки "вже бачили?" та для самого результату.
Обґрунтування: перевірка належності в set - O(1) в середньому, у списку - O(n). Тому наївний
варіант "if x not in result" працює за O(n^2), а з допоміжною множиною seen - за O(n).
Складність: set(a) - O(n) часу й пам'яті, але порядок не гарантується; unique_ordered - O(n) часу
й O(u) додаткової пам'яті. Елементи мають бути хешованими (списки як елементи не підійдуть).
Запуск: python 12.3.py  (виконує assert-тести й показує результат)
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


def unique_set(a):
    """Повертає множину унікальних елементів списку (порядок не зберігається).

    Параметри:
        a (list): список хешованих елементів.

    Повертає:
        set: множина різних елементів a.

    Виняток:
        TypeError: якщо елемент нехешований (наприклад, список).
    """
    return set(a)


def unique_ordered(a):
    """Повертає унікальні елементи списку в порядку першої появи.

    Параметри:
        a (list): список хешованих елементів (не змінюється).

    Повертає:
        list: новий список без повторів.

    Виняток:
        TypeError: якщо елемент нехешований.
    """
    seen = set()
    result = []
    for x in a:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result


def run_tests():
    assert unique_set([3, 1, 4, 1, 5]) == {1, 3, 4, 5}
    assert unique_ordered([3, 1, 4, 1, 5]) == [3, 1, 4, 5]
    assert unique_set(A) == {1, 2, 3, 4, 5, 6, 9}
    assert unique_ordered(A) == [3, 1, 4, 5, 9, 2, 6]
    assert unique_set([]) == set() and unique_ordered([]) == []
    assert unique_ordered([7, 7, 7]) == [7]
    assert unique_ordered(["б", "а", "б"]) == ["б", "а"]
    data = [3, 1, 3]
    unique_ordered(data)
    assert data == [3, 1, 3]                                  # вхідний список не змінено
    assert unique_ordered(A) == list(dict.fromkeys(A))        # еквівалентний прийом з dict
    try:
        unique_set([[1], [1]])
        assert False, "очікувався TypeError"
    except TypeError:
        pass


if __name__ == "__main__":
    run_tests()

    for lst in ([3, 1, 4, 1, 5], A):
        print(f"{lst} -> {format_set(unique_set(lst))} / {unique_ordered(lst)}")

    print()
    print(__doc__.strip())
