"""Задача 14.8. Клас Matrix - матриця на базі списку списків.

Запуск: python 14.8.py  (виконує перевірки assert і показує демонстрацію)
"""
import math


def _is_scalar(value):
    """Повертає True, якщо value - звичайне число (int або float, не bool)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class Matrix:
    """Матриця чисел m x n на базі списку списків.

    Операції: A + B (однакові розміри), A * число і число * A, A * B (кількість стовпців A
    дорівнює кількості рядків B), transpose(), A[i] (копія рядка), A[i, j] (елемент), A == B.
    При несумісних розмірах піднімається ValueError. Дані копіюються, тому зовнішні списки
    не впливають на матрицю.

    Атрибути:
        rows (int): кількість рядків (лише читання).
        cols (int): кількість стовпців (лише читання).
    """

    def __init__(self, data):
        """Створює матрицю.

        Параметри:
            data (list[list[int | float]]): непорожній прямокутний список рядків-чисел.

        Виняток:
            ValueError: якщо data порожній, нерівномірний або містить не скінченні числа.
        """
        if not isinstance(data, (list, tuple)) or len(data) == 0:
            raise ValueError("матриця має бути непорожнім списком рядків")
        rows = []
        for row in data:
            if not isinstance(row, (list, tuple)) or len(row) == 0:
                raise ValueError(f"кожен рядок має бути непорожнім списком, отримано {row!r}")
            for value in row:
                if not _is_scalar(value) or not math.isfinite(value):
                    raise ValueError(f"елемент має бути скінченним числом, отримано {value!r}")
            rows.append(list(row))
        if any(len(row) != len(rows[0]) for row in rows):
            raise ValueError("усі рядки матриці мають мати однакову довжину")
        self._data = rows

    @property
    def rows(self):
        """Кількість рядків."""
        return len(self._data)

    @property
    def cols(self):
        """Кількість стовпців."""
        return len(self._data[0])

    def transpose(self):
        """Повертає транспоновану матрицю (рядки стають стовпцями)."""
        return Matrix([[self._data[i][j] for i in range(self.rows)] for j in range(self.cols)])

    def __add__(self, other):
        """Сума матриць однакового розміру.

        Виняток:
            ValueError: якщо розміри різні.
        """
        if not isinstance(other, Matrix):
            return NotImplemented
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError(f"розміри не збігаються: {self.rows}x{self.cols} і {other.rows}x{other.cols}")
        return Matrix([[self._data[i][j] + other._data[i][j] for j in range(self.cols)]
                       for i in range(self.rows)])

    def __mul__(self, other):
        """Множення на число (поелементно) або на матрицю (матричний добуток).

        Виняток:
            ValueError: якщо кількість стовпців першої матриці не дорівнює кількості рядків другої.
        """
        if _is_scalar(other):
            return Matrix([[x * other for x in row] for row in self._data])
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.cols != other.rows:
            raise ValueError(f"несумісні розміри для добутку: {self.rows}x{self.cols} * {other.rows}x{other.cols}")
        result = []
        for i in range(self.rows):
            row = []
            for j in range(other.cols):
                total = 0
                for k in range(self.cols):
                    total += self._data[i][k] * other._data[k][j]
                row.append(total)
            result.append(row)
        return Matrix(result)

    def __rmul__(self, other):
        """Число * матриця."""
        if _is_scalar(other):
            return self * other
        return NotImplemented

    def __getitem__(self, index):
        """A[i] - копія i-го рядка; A[i, j] - елемент у рядку i та стовпці j.

        Виняток:
            IndexError: якщо індекс поза межами або вказано не два індекси.
        """
        if isinstance(index, tuple):
            if len(index) != 2:
                raise IndexError("потрібні два індекси: A[i, j]")
            i, j = index
            return self._data[i][j]
        return list(self._data[index])

    def __eq__(self, other):
        """Матриці рівні, якщо збігаються розміри та всі елементи."""
        if not isinstance(other, Matrix):
            return NotImplemented
        return self._data == other._data

    __hash__ = None  # матриця - змінна за природою даних, хешувати не будемо

    def __str__(self):
        """Зрозумілий опис: рядки матриці вирівняно стовпчиками."""
        return "\n".join("  ".join(f"{x:>6g}" for x in row) for row in self._data)

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Matrix({self._data!r})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас Matrix за допомогою assert."""
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])
    assert a + b == Matrix([[6, 8], [10, 12]])
    assert a * 2 == Matrix([[2, 4], [6, 8]]) and 2 * a == a * 2
    assert a * 0.5 == Matrix([[0.5, 1.0], [1.5, 2.0]])
    assert a * b == Matrix([[19, 22], [43, 50]])
    assert Matrix([[1, 2, 3], [4, 5, 6]]) * Matrix([[1], [0], [2]]) == Matrix([[7], [16]])   # 2x3 * 3x1
    assert Matrix([[1, 2, 3], [4, 5, 6]]).transpose() == Matrix([[1, 4], [2, 5], [3, 6]])
    assert a.transpose().transpose() == a
    assert a * Matrix([[1, 0], [0, 1]]) == a                      # одинична матриця
    # індексація
    assert a[1, 0] == 3 and a[0] == [1, 2] and (a.rows, a.cols) == (2, 2)
    row = a[0]
    row[0] = 99
    assert a[0, 0] == 1                                          # a[i] повертає копію
    assert raises(IndexError, lambda: a[2]) and raises(IndexError, lambda: a[0, 5])
    assert raises(IndexError, lambda: a[0, 1, 2])
    # зовнішній список не впливає на матрицю
    source = [[1, 2], [3, 4]]
    m = Matrix(source)
    source[0][0] = 100
    assert m[0, 0] == 1
    # несумісні розміри
    assert raises(ValueError, lambda: Matrix([[1, 2]]) + a)
    assert raises(ValueError, lambda: Matrix([[1, 2, 3]]) * a)
    assert raises(TypeError, lambda: a + 1) and raises(TypeError, lambda: a * "x")
    # некоректне створення
    for bad in ([], [[]], [[1, 2], [3]], [[1, "a"]], [[True]], [[float("nan")]], "12", [1, 2]):
        assert raises(ValueError, Matrix, bad), bad
    assert repr(a) == "Matrix([[1, 2], [3, 4]])"


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])
    c = Matrix([[1, 2, 3], [4, 5, 6]])
    print("A =", repr(a))
    print("A + B =\n" + str(a + b))
    print("A * 2 =\n" + str(a * 2))
    print("A * B =\n" + str(a * b))
    print("C =\n" + str(c))
    print("C^T =\n" + str(c.transpose()))
    print("A[1, 0] =", a[1, 0], "| A[0] =", a[0])
    try:
        a + c
    except ValueError as e:
        print("A + C ->", e)
