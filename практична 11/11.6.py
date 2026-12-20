"""Задача 11.6. Сортування за спаданням і за ключем (на основі вставок).

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.6.py  (виконує assert-тести й показує результати)
"""

# Тестові набори з умови задачі
SETS = {
    "A": [5, 2, 9, 1, 5, 6],  # звичайний, з повтором
    "B": [1, 2, 3, 4, 5],     # уже відсортований
    "C": [5, 4, 3, 2, 1],     # зворотний порядок
    "D": [],                  # порожній
    "E": [7],                 # один елемент
}
EXPECTED = {
    "A": [1, 2, 5, 5, 6, 9],
    "B": [1, 2, 3, 4, 5],
    "C": [1, 2, 3, 4, 5],
    "D": [],
    "E": [7],
}


def insertion_sort_by(a, key=None, reverse=False):
    """Сортує список вставками за ключем і/або за спаданням (на місці, стабільно).

    Параметри:
        a (list): список елементів; змінюється на місці.
        key (callable | None): функція ключа (наприклад, abs); None - порівнювати самі елементи.
        reverse (bool): True - сортувати за спаданням ключа.

    Повертає:
        tuple[int, int]: (кількість порівнянь, кількість обмінів).
    """
    comparisons = 0
    swaps = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            left = a[j - 1]
            right = a[j]
            if key is not None:
                left = key(left)
                right = key(right)
            comparisons += 1
            if reverse:
                out_of_order = left < right
            else:
                out_of_order = left > right
            if out_of_order:
                a[j - 1], a[j] = a[j], a[j - 1]
                swaps += 1
                j -= 1
            else:
                break
    return comparisons, swaps


def sort_desc(a):
    """Сортує список за спаданням (на місці).

    Параметри:
        a (list): список порівнюваних елементів.

    Повертає:
        tuple[int, int]: (кількість порівнянь, кількість обмінів).
    """
    return insertion_sort_by(a, reverse=True)


def sort_by_key(a, key, reverse=False):
    """Сортує список за ключем (на місці, стабільно: рівні ключі зберігають порядок).

    Параметри:
        a (list): список елементів.
        key (callable): функція, що повертає ключ порівняння (наприклад, abs).
        reverse (bool): True - за спаданням ключа.

    Повертає:
        tuple[int, int]: (кількість порівнянь, кількість обмінів).
    """
    return insertion_sort_by(a, key=key, reverse=reverse)


def run_tests():
    # за спаданням
    for name, original in SETS.items():
        a = original[:]
        sort_desc(a)
        assert a == EXPECTED[name][::-1], name
    # за модулем (приклад з умови)
    a = [-5, 2, -1, 3]
    sort_by_key(a, abs)
    assert a == [-1, 2, 3, -5]
    # стабільність: рівні ключі зберігають початковий порядок
    a = [2, -2, 1, -1]
    sort_by_key(a, abs)
    assert a == [1, -1, 2, -2]
    # за ключем і за спаданням одночасно
    a = [-5, 2, -1, 3]
    sort_by_key(a, abs, reverse=True)
    assert a == [-5, 3, 2, -1]
    # ключ - довжина рядка
    words = ["ccc", "a", "bb", "dd"]
    sort_by_key(words, len)
    assert words == ["a", "bb", "dd", "ccc"]
    # порожній та одноелементний списки
    a = []
    assert sort_by_key(a, abs) == (0, 0) and a == []
    a = [7]
    assert sort_desc(a) == (0, 0) and a == [7]


if __name__ == "__main__":
    run_tests()

    print("Сортування за спаданням (набори A-E)")
    for name, original in SETS.items():
        a = original[:]
        sort_desc(a)
        print(f"{name}: {original} -> {a}")
    print()
    a = [-5, 2, -1, 3]
    sort_by_key(a, abs)
    print(f"За модулем: [-5, 2, -1, 3] -> {a}")
    a = [-5, 2, -1, 3]
    sort_by_key(a, abs, reverse=True)
    print(f"За модулем, за спаданням: [-5, 2, -1, 3] -> {a}")
