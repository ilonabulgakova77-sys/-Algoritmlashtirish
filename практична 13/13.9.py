"""Задача 13.9. safe_divide(a, b) та власне виключення InvalidGradeError.

safe_divide перехоплює ZeroDivisionError і TypeError окремими except та повертає None.
InvalidGradeError - власний підклас ValueError: його піднімає check_grade для балу поза 0..100.
(Файлів у цій задачі немає, `except:` без типу не використовується.)
Запуск: python 13.9.py
"""


def safe_divide(a, b):
    """Ділить a на b і повертає результат; при помилці повертає None.

    Параметри:
        a (int | float): діленик.
        b (int | float): дільник.

    Повертає:
        float | None: частка a / b, або None, якщо b == 0 (ZeroDivisionError)
            чи аргументи не числа (TypeError).
    """
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError:
        return None


class InvalidGradeError(ValueError):
    """Бал поза діапазоном 0..100.

    Атрибути:
        grade: некоректне значення балу.
    """

    def __init__(self, grade):
        self.grade = grade
        super().__init__(f"бал {grade!r} поза діапазоном 0..100")


def check_grade(grade):
    """Перевіряє, що бал лежить у межах 0..100 включно.

    Параметри:
        grade (int | float): бал.

    Повертає:
        int | float: той самий бал, якщо він коректний.

    Виняток:
        InvalidGradeError: якщо бал менший за 0 або більший за 100.
    """
    if grade < 0 or grade > 100:
        raise InvalidGradeError(grade)
    return grade


def run_tests():
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(1, 0) is None              # ZeroDivisionError
    assert safe_divide(0, 0) is None
    assert safe_divide("a", 2) is None            # TypeError
    assert safe_divide(5, "x") is None
    assert safe_divide(None, 1) is None
    assert safe_divide(0, 5) == 0.0
    assert safe_divide(-6, 3) == -2.0
    assert safe_divide(1.5, 0.5) == 3.0

    # коректні бали, у тому числі межові
    for grade in (0, 100, 55, 55.5):
        assert check_grade(grade) == grade
    # некоректні бали
    for grade in (-1, 101, 100.5, -0.01):
        try:
            check_grade(grade)
            assert False, f"очікувався InvalidGradeError для {grade}"
        except InvalidGradeError as e:
            assert e.grade == grade and "0..100" in str(e)
    # InvalidGradeError є підкласом ValueError, тому його можна перехопити й так
    assert issubclass(InvalidGradeError, ValueError)
    try:
        check_grade(120)
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    run_tests()

    for a, b in ((10, 2), (1, 0), ("a", 2)):
        print(f"safe_divide({a!r}, {b!r}) -> {safe_divide(a, b)}")
    for grade in (95, 0, -1, 101):
        try:
            print(f"бал {grade}: коректний ({check_grade(grade)})")
        except InvalidGradeError as e:
            print(f"бал {grade}: помилка - {e}")
