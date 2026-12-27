"""Задача 14.3. Клас Student - прізвище, група, оцінки.

Запуск: python 14.3.py  (виконує перевірки assert і показує демонстрацію)
"""
import math


def _check_score(score):
    """Перевіряє, що оцінка - скінченне число в межах 0..100.

    Параметри:
        score: перевіряване значення.

    Повертає:
        int | float: та сама оцінка.

    Виняток:
        ValueError: якщо score не число або поза діапазоном 0..100.
    """
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise ValueError(f"оцінка має бути числом, отримано {score!r}")
    if not math.isfinite(score) or score < 0 or score > 100:
        raise ValueError(f"оцінка має бути в межах 0..100, отримано {score!r}")
    return score


def _non_empty(text, name):
    """Перевіряє, що text - непорожній рядок (після видалення пробілів по краях).

    Параметри:
        text: перевіряване значення.
        name (str): назва параметра для повідомлення про помилку.

    Повертає:
        str: рядок без пробілів по краях.

    Виняток:
        ValueError: якщо text не рядок або порожній.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError(f"{name} має бути непорожнім рядком, отримано {text!r}")
    return text.strip()


class Student:
    """Студент: прізвище, група та список оцінок за 100-бальною шкалою.

    len(student) - кількість оцінок. Увага: студент без оцінок має довжину 0,
    тому в умові `if student:` він вважається "порожнім" (хибним).

    Атрибути:
        surname (str): прізвище (лише читання).
        group (str): група (лише читання).
        grades (tuple): копія списку оцінок (лише читання).
    """

    def __init__(self, surname, group, grades=None):
        """Створює студента.

        Параметри:
            surname (str): прізвище, непорожній рядок.
            group (str): назва групи, непорожній рядок.
            grades (iterable | None): початкові оцінки (кожна 0..100); None - без оцінок.

        Виняток:
            ValueError: якщо прізвище чи група порожні, grades не є набором чисел
                або якась оцінка поза діапазоном 0..100.
        """
        self._surname = _non_empty(surname, "прізвище")
        self._group = _non_empty(group, "група")
        self._grades = []
        if grades is not None:
            try:
                items = list(grades)
            except TypeError:
                raise ValueError(f"оцінки мають бути набором чисел, отримано {grades!r}") from None
            for score in items:
                self._grades.append(_check_score(score))

    @property
    def surname(self):
        """Прізвище студента."""
        return self._surname

    @property
    def group(self):
        """Група студента."""
        return self._group

    @property
    def grades(self):
        """Оцінки студента (копія у вигляді кортежу)."""
        return tuple(self._grades)

    def add_grade(self, score):
        """Додає оцінку.

        Параметри:
            score (int | float): оцінка в межах 0..100.

        Виняток:
            ValueError: якщо оцінка не число або поза діапазоном (список при цьому не змінюється).
        """
        self._grades.append(_check_score(score))

    def average(self):
        """Повертає середній бал або None, якщо оцінок ще немає."""
        if not self._grades:
            return None
        return sum(self._grades) / len(self._grades)

    def best(self):
        """Повертає найвищу оцінку або None, якщо оцінок ще немає."""
        if not self._grades:
            return None
        return max(self._grades)

    def ects(self):
        """Повертає оцінку ECTS за середнім балом або None, якщо оцінок немає.

        Шкала: A 90-100, B 82-89, C 74-81, D 64-73, E 60-63, FX 35-59, F 0-34.
        """
        avg = self.average()
        if avg is None:
            return None
        if avg >= 90:
            return "A"
        if avg >= 82:
            return "B"
        if avg >= 74:
            return "C"
        if avg >= 64:
            return "D"
        if avg >= 60:
            return "E"
        if avg >= 35:
            return "FX"
        return "F"

    def __len__(self):
        """Кількість оцінок."""
        return len(self._grades)

    def __str__(self):
        """Зрозумілий опис для користувача."""
        if not self._grades:
            return f"{self._surname} (група {self._group}): оцінок немає"
        return (f"{self._surname} (група {self._group}): оцінок {len(self)}, "
                f"середній {self.average():.2f}, найкраща {self.best():g}, ECTS {self.ects()}")

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Student({self._surname!r}, {self._group!r}, grades={self._grades!r})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас Student за допомогою assert."""
    s = Student("Шевченко", "КН-11", [92, 74, 92, 58])
    assert len(s) == 4 and s.average() == 79.0 and s.best() == 92 and s.ects() == "C"
    s.add_grade(100)
    assert len(s) == 5 and s.best() == 100 and s.average() == 83.2 and s.ects() == "B"
    # некоректні оцінки не змінюють студента
    for bad in (101, -1, "90", None, True, float("nan")):
        assert raises(ValueError, s.add_grade, bad), bad
    assert len(s) == 5
    # студент без оцінок
    e = Student("Іваненко", "КН-12")
    assert len(e) == 0 and e.average() is None and e.best() is None and e.ects() is None
    # межі шкали ECTS за середнім
    for score, grade in ((90, "A"), (89, "B"), (82, "B"), (81, "C"), (74, "C"), (73, "D"),
                         (64, "D"), (63, "E"), (60, "E"), (59, "FX"), (35, "FX"), (34, "F"), (0, "F")):
        assert Student("Т", "Г", [score]).ects() == grade, score
    # зовнішній список оцінок і властивість grades не дають змінити внутрішній стан
    source = [50, 60]
    t = Student("Ткач", "КН-11", source)
    source.append(100)
    assert len(t) == 2 and isinstance(t.grades, tuple)
    assert repr(t) == "Student('Ткач', 'КН-11', grades=[50, 60])"
    # некоректне створення
    assert raises(ValueError, Student, "", "КН-11")
    assert raises(ValueError, Student, "Ткач", "   ")
    assert raises(ValueError, Student, 5, "КН-11")
    assert raises(ValueError, Student, "Ткач", "КН-11", [50, 101])
    assert raises(ValueError, Student, "Ткач", "КН-11", 5)
    assert raises(ValueError, Student, "Ткач", "КН-11", "90")


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    s = Student("Шевченко", "КН-11", [92, 74, 92, 58])
    print(s)
    s.add_grade(100)
    print(s)
    print("кількість оцінок:", len(s), "| repr:", repr(s))
    print(Student("Іваненко", "КН-12"))
    try:
        s.add_grade(105)
    except ValueError as e:
        print("add_grade(105) ->", e)
