"""Задача 12.6. Словник "прізвище -> бал", найкращий і найгірший студент.

Структура даних: кортеж (прізвище, бал) - незмінний запис про студента; словник
"прізвище -> бал" - для доступу до балу за прізвищем.
Обґрунтування: у словнику пошук балу за прізвищем O(1), у списку пар - O(n). Найкращого й найгіршого
знаходимо одним проходом (O(n)), без сортування O(n log n).
Складність: побудова словника O(n), пошук екстремумів O(n), пам'ять O(n).
Прізвища мають бути унікальними (повтор дає ValueError, щоб не втратити дані мовчки).
При однакових балах обирається студент, що йде першим у списку.
Запуск: python 12.6.py  (виконує assert-тести й показує результат)
"""

# Тестові дані з умови
TEXT = "алгоритм це послідовність дій алгоритм має бути скінченним"
A = [3, 1, 4, 1, 5, 9, 2, 6, 5]
B = [1, 5, 7, 9, 11]
STUDENTS = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]


def build_scores(students):
    """Будує словник "прізвище -> бал" зі списку пар.

    Параметри:
        students (list[tuple[str, int]]): пари (прізвище, бал).

    Повертає:
        dict[str, int]: словник у порядку вхідного списку.

    Виняток:
        ValueError: якщо прізвище повторюється.
    """
    scores = {}
    for name, score in students:
        if name in scores:
            raise ValueError(f"повторне прізвище: {name}")
        scores[name] = score
    return scores


def best_and_worst(scores):
    """Знаходить студента з найвищим і з найнижчим балом одним проходом.

    Параметри:
        scores (dict[str, int]): словник "прізвище -> бал".

    Повертає:
        tuple[tuple[str, int], tuple[str, int]]: (найкращий, найгірший) як пари (прізвище, бал);
            при рівних балах - той, що першим у словнику.

    Виняток:
        ValueError: якщо словник порожній.
    """
    if not scores:
        raise ValueError("порожній словник")
    best = None
    worst = None
    for name, score in scores.items():
        if best is None or score > best[1]:
            best = (name, score)
        if worst is None or score < worst[1]:
            worst = (name, score)
    return best, worst


def run_tests():
    scores = build_scores(STUDENTS)
    assert scores == {"Шевченко": 92, "Коваль": 74, "Бондар": 92, "Ткач": 58}
    assert best_and_worst(scores) == (("Шевченко", 92), ("Ткач", 58))   # рівні 92 - перший у списку
    assert best_and_worst({"Іваненко": 50}) == (("Іваненко", 50), ("Іваненко", 50))
    assert best_and_worst({"А": 70, "Б": 70}) == (("А", 70), ("А", 70))
    assert best_and_worst({"А": 0, "Б": 100}) == (("Б", 100), ("А", 0))
    assert build_scores([]) == {}
    for bad in (lambda: build_scores([("А", 1), ("А", 2)]), lambda: best_and_worst({})):
        try:
            bad()
            assert False, "очікувався ValueError"
        except ValueError:
            pass


if __name__ == "__main__":
    run_tests()

    scores = build_scores(STUDENTS)
    best, worst = best_and_worst(scores)
    print(f"словник: {scores}")
    print(f"найкращий: {best[0]} ({best[1]}), найгірший: {worst[0]} ({worst[1]})")

    print()
    print(__doc__.strip())
