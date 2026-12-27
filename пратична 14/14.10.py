"""Задача 14.10. Ієрархія Person -> Student, Teacher та клас University.

Запуск: python 14.10.py  (виконує перевірки assert і показує демонстрацію)
"""
import math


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


def _check_int(value, name, low, high=None):
    """Перевіряє, що value - ціле число не менше low (і не більше high, якщо задано).

    Параметри:
        value: перевіряване значення.
        name (str): назва параметра для повідомлення про помилку.
        low (int): мінімально допустиме значення.
        high (int | None): максимально допустиме значення або None.

    Повертає:
        int: те саме значення.

    Виняток:
        ValueError: якщо value не ціле або поза межами.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} має бути цілим числом, отримано {value!r}")
    if value < low or (high is not None and value > high):
        limit = f">= {low}" if high is None else f"{low}..{high}"
        raise ValueError(f"{name} має бути {limit}, отримано {value}")
    return value


class Person:
    """Людина: прізвище та вік.

    Базовий клас ієрархії. Метод info() перевизначається в нащадках, а __str__ викликає info(),
    тому print(person) працює поліморфно.

    Атрибути:
        surname (str): прізвище (лише читання).
        age (int): вік у роках (лише читання).
    """

    def __init__(self, surname, age):
        """Створює людину.

        Параметри:
            surname (str): прізвище, непорожній рядок.
            age (int): вік, 0..120.

        Виняток:
            ValueError: якщо прізвище порожнє або вік не ціле число в межах 0..120.
        """
        self._surname = _non_empty(surname, "прізвище")
        self._age = _check_int(age, "вік", 0, 120)

    @property
    def surname(self):
        """Прізвище."""
        return self._surname

    @property
    def age(self):
        """Вік у роках."""
        return self._age

    def info(self):
        """Повертає короткий опис людини."""
        return f"Особа {self._surname}, {self._age} р."

    def __str__(self):
        """Зрозумілий опис (викликає info() поточного класу)."""
        return self.info()

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Person({self._surname!r}, {self._age!r})"


class Student(Person):
    """Студент: людина з групою та оцінками (0..100).

    Атрибути:
        group (str): група (лише читання).
        grades (tuple): копія списку оцінок (лише читання).
    """

    def __init__(self, surname, group, age, grades=None):
        """Створює студента.

        Параметри:
            surname (str): прізвище.
            group (str): група, непорожній рядок.
            age (int): вік, 0..120.
            grades (iterable | None): початкові оцінки (цілі 0..100) або None.

        Виняток:
            ValueError: якщо якийсь аргумент некоректний.
        """
        super().__init__(surname, age)
        self._group = _non_empty(group, "група")
        self._grades = []
        if grades is not None:
            try:
                items = list(grades)
            except TypeError:
                raise ValueError(f"оцінки мають бути набором чисел, отримано {grades!r}") from None
            for score in items:
                self._grades.append(_check_int(score, "оцінка", 0, 100))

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
            score (int): ціла оцінка 0..100.

        Виняток:
            ValueError: якщо оцінка некоректна.
        """
        self._grades.append(_check_int(score, "оцінка", 0, 100))

    def average(self):
        """Повертає середній бал або None, якщо оцінок немає."""
        if not self._grades:
            return None
        return sum(self._grades) / len(self._grades)

    def info(self):
        """Повертає опис студента (перевизначений метод)."""
        avg = self.average()
        avg_text = "немає оцінок" if avg is None else f"середній бал {avg:.1f}"
        return f"Студент {self._surname}, {self._age} р., група {self._group}, {avg_text}"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Student({self._surname!r}, {self._group!r}, {self._age!r}, grades={self._grades!r})"


class Teacher(Person):
    """Викладач: людина з предметом і стажем.

    Атрибути:
        subject (str): предмет (лише читання).
        experience (int): стаж у роках (лише читання).
    """

    def __init__(self, surname, age, subject, experience):
        """Створює викладача.

        Параметри:
            surname (str): прізвище.
            age (int): вік, 0..120.
            subject (str): предмет, непорожній рядок.
            experience (int): стаж у роках, 0..age.

        Виняток:
            ValueError: якщо аргумент некоректний або стаж перевищує вік.
        """
        super().__init__(surname, age)
        self._subject = _non_empty(subject, "предмет")
        self._experience = _check_int(experience, "стаж", 0, age)

    @property
    def subject(self):
        """Предмет, який веде викладач."""
        return self._subject

    @property
    def experience(self):
        """Стаж у роках."""
        return self._experience

    def info(self):
        """Повертає опис викладача (перевизначений метод)."""
        return f"Викладач {self._surname}, {self._age} р., предмет: {self._subject}, стаж {self._experience} р."

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Teacher({self._surname!r}, {self._age!r}, {self._subject!r}, {self._experience!r})"


class University:
    """Університет зі списком людей (студентів, викладачів та інших осіб).

    len(university) - кількість людей; for person in university - перебір.
    Увага: порожній університет має довжину 0 і в умові `if university:` вважається хибним.
    """

    def __init__(self, name):
        """Створює університет.

        Параметри:
            name (str): назва, непорожній рядок.

        Виняток:
            ValueError: якщо назва порожня.
        """
        self._name = _non_empty(name, "назва")
        self._people = []

    def add(self, person):
        """Додає людину (будь-якого класу ієрархії Person).

        Параметри:
            person (Person): екземпляр Person, Student або Teacher.

        Виняток:
            ValueError: якщо person не належить до ієрархії Person.
        """
        if not isinstance(person, Person):
            raise ValueError(f"очікувався Person, отримано {person!r}")
        self._people.append(person)

    def students(self):
        """Повертає список студентів (екземплярів Student)."""
        return [p for p in self._people if isinstance(p, Student)]

    def teachers(self):
        """Повертає список викладачів (екземплярів Teacher)."""
        return [p for p in self._people if isinstance(p, Teacher)]

    def __len__(self):
        """Кількість людей в університеті."""
        return len(self._people)

    def __iter__(self):
        """Перебір людей у порядку додавання."""
        return iter(list(self._people))

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return (f"{self._name}: {len(self)} осіб "
                f"(студентів {len(self.students())}, викладачів {len(self.teachers())})")

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"University({self._name!r}) з {len(self)} особами"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def make_university():
    """Створює університет із тестовими даними (допоміжна функція)."""
    uni = University("КНУ")
    uni.add(Student("Шевченко", "КН-11", 19, [92, 85]))
    uni.add(Student("Бондар", "КН-12", 20))
    uni.add(Teacher("Коваль", 45, "Алгоритми", 20))
    uni.add(Person("Ткач", 30))
    return uni


def run_checks():
    """Перевіряє ієрархію та клас University за допомогою assert."""
    uni = make_university()
    assert len(uni) == 4 and len(uni.students()) == 2 and len(uni.teachers()) == 1
    # isinstance та успадкування
    s, t, p = uni.students()[0], uni.teachers()[0], Person("Ткач", 30)
    assert isinstance(s, Student) and isinstance(s, Person) and not isinstance(s, Teacher)
    assert isinstance(t, Teacher) and isinstance(t, Person) and not isinstance(t, Student)
    assert isinstance(p, Person) and not isinstance(p, (Student, Teacher))
    assert issubclass(Student, Person) and issubclass(Teacher, Person)
    # поліморфізм: той самий виклик info() дає різні результати
    assert [x.info().split()[0] for x in uni] == ["Студент", "Студент", "Викладач", "Особа"]
    assert s.info() == "Студент Шевченко, 19 р., група КН-11, середній бал 88.5"
    assert uni.students()[1].info().endswith("немає оцінок")
    assert t.info() == "Викладач Коваль, 45 р., предмет: Алгоритми, стаж 20 р."
    assert p.info() == "Особа Ткач, 30 р." and str(t) == t.info()
    assert str(uni) == "КНУ: 4 осіб (студентів 2, викладачів 1)"
    assert repr(t) == "Teacher('Коваль', 45, 'Алгоритми', 20)"
    # add приймає лише людей
    for bad in ("Іваненко", None, 5):
        assert raises(ValueError, uni.add, bad), bad
    assert len(uni) == 4
    # валідація
    for bad in (("", 20), ("Т", -1), ("Т", 121), ("Т", "20"), ("Т", True), (5, 20)):
        assert raises(ValueError, Person, *bad), bad
    assert raises(ValueError, Student, "Т", "", 20)
    assert raises(ValueError, Student, "Т", "КН-1", 20, [50, 101])
    assert raises(ValueError, Student, "Т", "КН-1", 20, 5)
    assert raises(ValueError, s.add_grade, 101) and raises(ValueError, s.add_grade, 85.5)
    assert raises(ValueError, Teacher, "Т", 30, "", 5)
    assert raises(ValueError, Teacher, "Т", 30, "Фізика", 31)      # стаж більший за вік
    assert raises(ValueError, Teacher, "Т", 30, "Фізика", -1)
    assert raises(ValueError, University, "  ")


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    uni = make_university()
    print(uni)
    print("\nПоліморфізм: ті самі виклики info() у різних класів")
    for person in uni:
        print("  ", person.info())
    print("\nisinstance:")
    for person in uni:
        print(f"  {type(person).__name__:<8} Person={isinstance(person, Person)!s:<5} "
              f"Student={isinstance(person, Student)!s:<5} Teacher={isinstance(person, Teacher)}")
    print("\nСтуденти:", [p.surname for p in uni.students()])
    print("Викладачі:", [p.surname for p in uni.teachers()])
    print("repr:", repr(uni.teachers()[0]))
