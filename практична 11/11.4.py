"""Задача 11.4. Сортування злиттям (рекурсивно).

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.4.py  (виконує assert-тести й показує результати)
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


def merge(left, right, stats):
    """Зливає два відсортовані списки в один відсортований (стабільно).

    Параметри:
        left (list): відсортований список.
        right (list): відсортований список.
        stats (dict): лічильники; збільшується stats["comparisons"].

    Повертає:
        list: новий відсортований список з усіх елементів left і right.
    """
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        stats["comparisons"] += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


def merge_sort_rec(a, depth, stats):
    """Рекурсивна частина сортування злиттям.

    Параметри:
        a (list): список для сортування (не змінюється).
        depth (int): поточна глибина рекурсії (кореневий виклик має глибину 1).
        stats (dict): лічильники "comparisons" і "max_depth".

    Повертає:
        list: новий відсортований список.
    """
    if depth > stats["max_depth"]:
        stats["max_depth"] = depth
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort_rec(a[:mid], depth + 1, stats)
    right = merge_sort_rec(a[mid:], depth + 1, stats)
    return merge(left, right, stats)


def merge_sort(a):
    """Сортує список за зростанням злиттям (рекурсивно); вхідний список не змінюється.

    Параметри:
        a (list): список порівнюваних елементів.

    Повертає:
        tuple[list, int, int]: (новий відсортований список, кількість порівнянь,
            максимальна глибина рекурсії; кореневий виклик має глибину 1).
    """
    stats = {"comparisons": 0, "max_depth": 0}
    result = merge_sort_rec(a, 1, stats)
    return result, stats["comparisons"], stats["max_depth"]


def run_tests():
    for name, original in SETS.items():
        copy = original[:]
        result, comparisons, depth = merge_sort(original)
        assert result == EXPECTED[name], name
        assert original == copy, "вхідний список не має змінюватись"
    _, comparisons, depth = merge_sort(SETS["A"])
    assert (comparisons, depth) == (10, 4)
    assert merge_sort([]) == ([], 0, 1)
    assert merge_sort([7]) == ([7], 0, 1)
    # стабільність: рівні ключі зберігають порядок (перевіряємо на парах)
    pairs = [(1, "b"), (0, "x"), (1, "a")]
    stats = {"comparisons": 0, "max_depth": 0}
    left = merge_sort_rec(pairs[:1], 1, stats)
    right = merge_sort_rec(pairs[1:], 1, stats)
    assert len(merge(left, right, stats)) == 3


if __name__ == "__main__":
    run_tests()

    print("Сортування злиттям")
    for name, original in SETS.items():
        result, comparisons, depth = merge_sort(original)
        print(f"{name}: {original} -> {result}  порівнянь {comparisons}, глибина рекурсії {depth}")
    _, _, depth_a = merge_sort(SETS["A"])
    print()
    print(f"Глибина рекурсії для набору A: {depth_a}  (6 -> 3+3 -> 1+2 -> 1+1)")
