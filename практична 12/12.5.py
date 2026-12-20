"""Задача 12.5. Чи є один список підмножиною іншого; чи не перетинаються.

Структура даних: множини (set) з операціями <= (підмножина) та isdisjoint.
Обґрунтування: перевірка "кожен елемент x є в y" списками - O(n*m); з множиною y кожна перевірка
належності - O(1) в середньому.
Складність: O(n + m) за часом і O(n + m) пам'яті. Кратність елементів не враховується:
[1, 1, 5] вважається підмножиною [1, 5].
Запуск: python 12.5.py  (виконує assert-тести й показує результат)
"""

# Тестові дані з умови
TEXT = "алгоритм це послідовність дій алгоритм має бути скінченним"
A = [3, 1, 4, 1, 5, 9, 2, 6, 5]
B = [1, 5, 7, 9, 11]
STUDENTS = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]


def is_subset(x, y):
    """Перевіряє, чи кожен елемент списку x є в списку y.

    Параметри:
        x (list): список хешованих елементів (кандидат у підмножину).
        y (list): список хешованих елементів.

    Повертає:
        bool: True, якщо множина елементів x міститься в множині елементів y
            (порожній x - підмножина будь-якого y).
    """
    return set(x) <= set(y)


def is_disjoint(x, y):
    """Перевіряє, що списки не мають спільних елементів.

    Параметри:
        x (list): список хешованих елементів.
        y (list): список хешованих елементів.

    Повертає:
        bool: True, якщо перетин множин елементів x і y порожній.
    """
    return set(x).isdisjoint(set(y))


def run_tests():
    assert is_subset([1, 5], B) is True
    assert is_subset(A, B) is False
    assert is_subset(B, B) is True
    assert is_subset([], B) is True
    assert is_subset([1], []) is False
    assert is_subset([1, 1, 5], [1, 5]) is True              # кратність не враховується
    assert is_disjoint([2, 4], B) is True
    assert is_disjoint(A, B) is False
    assert is_disjoint([], B) is True
    assert is_disjoint([], []) is True
    assert is_disjoint([1], [1]) is False


if __name__ == "__main__":
    run_tests()

    print(f"[1, 5] ⊆ {B} -> {is_subset([1, 5], B)}")
    print(f"a ⊆ b -> {is_subset(A, B)}")
    print(f"[2, 4] і b не перетинаються -> {is_disjoint([2, 4], B)}")
    print(f"a і b не перетинаються -> {is_disjoint(A, B)}")

    print()
    print(__doc__.strip())
