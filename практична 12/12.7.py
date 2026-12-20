"""Задача 12.7. Групування студентів за оцінкою ECTS.

Структура даних: словник "оцінка -> список прізвищ".
Обґрунтування: ключ (оцінка) визначає групу, а значення - список, бо в групі може бути кілька
студентів і важливий порядок. Додавання до групи - O(1) (setdefault + append).
Складність: O(n) часу й пам'яті (оцінка для одного балу обчислюється за O(1)).
Шкала: A 90-100, B 82-89, C 74-81, D 64-73, E 60-63, FX 35-59, F 0-34.
У результаті є лише оцінки, що трапилися; порядок груп - за першою появою.
Запуск: python 12.7.py  (виконує assert-тести й показує результат)
"""

# Тестові дані з умови
TEXT = "алгоритм це послідовність дій алгоритм має бути скінченним"
A = [3, 1, 4, 1, 5, 9, 2, 6, 5]
B = [1, 5, 7, 9, 11]
STUDENTS = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]


def ects_grade(score):
    """Перетворює бал за 100-бальною шкалою на оцінку ECTS.

    Параметри:
        score (int): бал, 0 <= score <= 100.

    Повертає:
        str: одна з оцінок "A", "B", "C", "D", "E", "FX", "F".

    Виняток:
        ValueError: якщо бал поза діапазоном 0..100.
    """
    if score < 0 or score > 100:
        raise ValueError("бал має бути в межах 0..100")
    if score >= 90:
        return "A"
    if score >= 82:
        return "B"
    if score >= 74:
        return "C"
    if score >= 64:
        return "D"
    if score >= 60:
        return "E"
    if score >= 35:
        return "FX"
    return "F"


def group_by_grade(students):
    """Групує студентів за оцінкою ECTS.

    Параметри:
        students (list[tuple[str, int]]): пари (прізвище, бал).

    Повертає:
        dict[str, list[str]]: "оцінка -> прізвища" у порядку появи груп і студентів у вхідному списку.

    Виняток:
        ValueError: якщо якийсь бал поза діапазоном 0..100.
    """
    groups = {}
    for name, score in students:
        groups.setdefault(ects_grade(score), []).append(name)
    return groups


def run_tests():
    result = group_by_grade(STUDENTS)
    assert result == {"A": ["Шевченко", "Бондар"], "C": ["Коваль"], "FX": ["Ткач"]}
    assert list(result) == ["A", "C", "FX"]
    # межі шкали
    expected = {100: "A", 90: "A", 89: "B", 82: "B", 81: "C", 74: "C", 73: "D", 64: "D",
                63: "E", 60: "E", 59: "FX", 35: "FX", 34: "F", 0: "F"}
    for score, grade in expected.items():
        assert ects_grade(score) == grade, score
    assert group_by_grade([]) == {}
    assert group_by_grade([("А", 10), ("Б", 20)]) == {"F": ["А", "Б"]}
    for bad in (101, -1):
        try:
            ects_grade(bad)
            assert False, "очікувався ValueError"
        except ValueError:
            pass


if __name__ == "__main__":
    run_tests()

    print(group_by_grade(STUDENTS))

    print()
    print(__doc__.strip())
