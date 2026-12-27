"""Задача 14.7. Клас Time - час (години, хвилини, секунди).

Запуск: python 14.7.py  (виконує перевірки assert і показує демонстрацію)
"""
from functools import total_ordering


def _check_int(value, name):
    """Перевіряє, що value - ціле число (не bool).

    Параметри:
        value: перевіряване значення.
        name (str): назва параметра для повідомлення про помилку.

    Повертає:
        int: те саме значення.

    Виняток:
        ValueError: якщо value не ціле число.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} має бути цілим числом, отримано {value!r}")
    return value


@total_ordering
class Time:
    """Час або тривалість у годинах, хвилинах і секундах; незмінний.

    Години не обмежені зверху (щоб підтримувати тривалості понад добу): 0 <= год,
    0 <= хв < 60, 0 <= сек < 60. Підтримуються +, -, ==, <, >, <=, >=.

    Атрибути:
        hours (int): години (лише читання).
        minutes (int): хвилини (лише читання).
        seconds (int): секунди (лише читання).
    """

    def __init__(self, hours=0, minutes=0, seconds=0):
        """Створює час.

        Параметри:
            hours (int): години, >= 0.
            minutes (int): хвилини, 0..59.
            seconds (int): секунди, 0..59.

        Виняток:
            ValueError: якщо значення не цілі або поза допустимими межами.
        """
        _check_int(hours, "години")
        _check_int(minutes, "хвилини")
        _check_int(seconds, "секунди")
        if hours < 0:
            raise ValueError(f"години мають бути >= 0, отримано {hours}")
        if not 0 <= minutes < 60:
            raise ValueError(f"хвилини мають бути в межах 0..59, отримано {minutes}")
        if not 0 <= seconds < 60:
            raise ValueError(f"секунди мають бути в межах 0..59, отримано {seconds}")
        self._hours = hours
        self._minutes = minutes
        self._seconds = seconds

    @property
    def hours(self):
        """Години."""
        return self._hours

    @property
    def minutes(self):
        """Хвилини."""
        return self._minutes

    @property
    def seconds(self):
        """Секунди."""
        return self._seconds

    @classmethod
    def from_seconds(cls, total):
        """Створює час із загальної кількості секунд.

        Параметри:
            total (int): кількість секунд, >= 0.

        Виняток:
            ValueError: якщо total не ціле або від'ємне.
        """
        _check_int(total, "секунди")
        if total < 0:
            raise ValueError(f"кількість секунд має бути >= 0, отримано {total}")
        return cls(total // 3600, total % 3600 // 60, total % 60)

    def to_seconds(self):
        """Повертає загальну кількість секунд."""
        return self._hours * 3600 + self._minutes * 60 + self._seconds

    def __add__(self, other):
        """Сума двох моментів із переносом секунд у хвилини й хвилин у години."""
        if not isinstance(other, Time):
            return NotImplemented
        return Time.from_seconds(self.to_seconds() + other.to_seconds())

    def __sub__(self, other):
        """Різниця двох моментів.

        Виняток:
            ValueError: якщо other більший за self (від'ємний час неможливий).
        """
        if not isinstance(other, Time):
            return NotImplemented
        difference = self.to_seconds() - other.to_seconds()
        if difference < 0:
            raise ValueError(f"результат був би від'ємним: {self} - {other}")
        return Time.from_seconds(difference)

    def __eq__(self, other):
        """Моменти рівні, якщо рівні їхні загальні секунди."""
        if not isinstance(other, Time):
            return NotImplemented
        return self.to_seconds() == other.to_seconds()

    def __lt__(self, other):
        """Момент раніший, якщо в ньому менше секунд."""
        if not isinstance(other, Time):
            return NotImplemented
        return self.to_seconds() < other.to_seconds()

    def __hash__(self):
        """Хеш за загальними секундами (узгоджений з __eq__)."""
        return hash(self.to_seconds())

    def __str__(self):
        """Зрозумілий опис у форматі ГГ:ХХ:СС."""
        return f"{self._hours:02}:{self._minutes:02}:{self._seconds:02}"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Time({self._hours}, {self._minutes}, {self._seconds})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас Time за допомогою assert."""
    assert Time(1, 2, 5).to_seconds() == 3725
    assert Time.from_seconds(3725) == Time(1, 2, 5)
    assert Time(1, 40, 30) + Time(0, 30, 45) == Time(2, 11, 15)    # перенос секунд і хвилин
    assert Time(23, 59, 59) + Time(0, 0, 1) == Time(24, 0, 0)       # години не обмежені добою
    assert Time(2, 0, 0) - Time(0, 30, 15) == Time(1, 29, 45)
    assert Time(1, 0, 0) - Time(1, 0, 0) == Time(0, 0, 0)
    assert Time(1, 0, 0) < Time(1, 0, 1) and Time(2, 0, 0) > Time(1, 59, 59) and Time(1, 0, 0) <= Time(1, 0, 0)
    assert sorted([Time(2), Time(0, 5), Time(1, 30)]) == [Time(0, 5), Time(1, 30), Time(2)]
    assert str(Time(1, 2, 5)) == "01:02:05" and repr(Time(1, 2, 5)) == "Time(1, 2, 5)"
    assert Time().to_seconds() == 0 and str(Time(100, 0, 0)) == "100:00:00"
    # заборонені операції та значення
    assert raises(ValueError, lambda: Time(0, 10, 0) - Time(0, 20, 0))
    assert raises(TypeError, lambda: Time(1) + 5)
    for bad in ((-1, 0, 0), (0, 60, 0), (0, -1, 0), (0, 0, 60), (0, 0, -5), (1.5, 0, 0), ("1", 0, 0), (True, 0, 0)):
        assert raises(ValueError, Time, *bad), bad
    assert raises(ValueError, Time.from_seconds, -1) and raises(ValueError, Time.from_seconds, 1.5)


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    a, b = Time(1, 40, 30), Time(0, 30, 45)
    print(f"a = {a}, b = {b}")
    print(f"a.to_seconds() = {a.to_seconds()}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"b < a: {b < a}, repr: {a + b!r}")
    try:
        b - a
    except ValueError as e:
        print("b - a ->", e)
