"""Задача 14.4. Клас BankAccount - банківський рахунок.

Запуск: python 14.4.py  (виконує перевірки assert і показує демонстрацію)
"""
import math


def _check_money(amount, name, allow_zero=False):
    """Перевіряє суму: скінченне число, додатне (або невід'ємне при allow_zero=True).

    Параметри:
        amount: перевіряване значення.
        name (str): назва параметра для повідомлення про помилку.
        allow_zero (bool): чи допускається нуль.

    Повертає:
        int | float: та сама сума.

    Виняток:
        ValueError: якщо значення не число, не скінченне або не відповідає знаку.
    """
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise ValueError(f"{name} має бути числом, отримано {amount!r}")
    if not math.isfinite(amount) or amount < 0 or (amount == 0 and not allow_zero):
        sign = "невід'ємною" if allow_zero else "додатною"
        raise ValueError(f"{name} має бути скінченною {sign} сумою, отримано {amount!r}")
    return amount


class BankAccount:
    """Банківський рахунок із власником, балансом та історією операцій.

    Баланс доступний лише для читання (property): змінити його можна тільки через
    deposit() і withdraw(). Після кожної операції баланс округлюється до копійок.
    Не дозволяється від'ємний баланс.

    Атрибути:
        owner (str): власник рахунку (лише читання).
        balance (int | float): поточний баланс (лише читання).
    """

    def __init__(self, owner, balance=0):
        """Відкриває рахунок.

        Параметри:
            owner (str): власник, непорожній рядок.
            balance (int | float): початковий баланс, >= 0.

        Виняток:
            ValueError: якщо власник порожній або баланс некоректний чи від'ємний.
        """
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError(f"власник має бути непорожнім рядком, отримано {owner!r}")
        self._owner = owner.strip()
        self._balance = round(_check_money(balance, "початковий баланс", allow_zero=True), 2)
        self._history = [("відкриття", self._balance, self._balance)]

    @property
    def owner(self):
        """Власник рахунку."""
        return self._owner

    @property
    def balance(self):
        """Поточний баланс (змінити напряму не можна)."""
        return self._balance

    def deposit(self, amount):
        """Поповнює рахунок.

        Параметри:
            amount (int | float): сума поповнення, amount > 0.

        Повертає:
            int | float: новий баланс.

        Виняток:
            ValueError: якщо сума некоректна.
        """
        _check_money(amount, "сума поповнення")
        self._balance = round(self._balance + amount, 2)
        self._history.append(("поповнення", amount, self._balance))
        return self._balance

    def withdraw(self, amount):
        """Знімає кошти з рахунку.

        Параметри:
            amount (int | float): сума зняття, amount > 0.

        Повертає:
            int | float: новий баланс.

        Виняток:
            ValueError: якщо сума некоректна або коштів недостатньо (баланс і історія не змінюються).
        """
        _check_money(amount, "сума зняття")
        if amount > self._balance:
            raise ValueError(f"недостатньо коштів: на рахунку {self._balance}, потрібно {amount}")
        self._balance = round(self._balance - amount, 2)
        self._history.append(("зняття", amount, self._balance))
        return self._balance

    def history(self):
        """Повертає копію списку операцій.

        Повертає:
            list[tuple[str, int | float, int | float]]: кортежі (операція, сума, баланс після операції).
        """
        return list(self._history)

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return f"Рахунок {self._owner}: {self._balance:.2f} грн"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"BankAccount(owner={self._owner!r}, balance={self._balance!r})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас BankAccount за допомогою assert."""
    acc = BankAccount("Іваненко", 1000)
    assert acc.deposit(500) == 1500 and acc.withdraw(200.5) == 1299.5
    assert acc.history() == [("відкриття", 1000, 1000), ("поповнення", 500, 1500), ("зняття", 200.5, 1299.5)]
    # від'ємний баланс заборонено; стан не змінюється
    before_balance, before_history = acc.balance, acc.history()
    assert raises(ValueError, acc.withdraw, 5000)
    assert acc.balance == before_balance and acc.history() == before_history
    assert acc.withdraw(1299.5) == 0                               # зняти все - можна
    # некоректні суми
    for bad in (0, -10, "50", None, True, float("inf")):
        assert raises(ValueError, acc.deposit, bad), bad
        assert raises(ValueError, acc.withdraw, bad), bad
    # баланс лише для читання; history() віддає копію
    assert raises(AttributeError, setattr, acc, "balance", 1_000_000)
    acc.history().append(("зламано", 0, 0))
    assert len(acc.history()) == 4
    # округлення до копійок
    cents = BankAccount("Т", 0.1)
    cents.deposit(0.2)
    assert cents.balance == 0.3
    # створення
    assert BankAccount("Т").balance == 0
    assert raises(ValueError, BankAccount, "")
    assert raises(ValueError, BankAccount, "Т", -1)
    assert raises(ValueError, BankAccount, 5, 10)
    assert repr(BankAccount("Т", 10)) == "BankAccount(owner='Т', balance=10)"


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    acc = BankAccount("Іваненко", 1000)
    acc.deposit(500)
    acc.withdraw(200.5)
    print(acc)
    for kind, amount, balance in acc.history():
        print(f"  {kind:<10} {amount:>8} -> баланс {balance}")
    for action, value in (("зняти", 5000), ("поповнити", -10)):
        try:
            (acc.withdraw if action == "зняти" else acc.deposit)(value)
        except ValueError as e:
            print(f"{action} {value}: {e}")
    try:
        acc.balance = 10 ** 6
    except AttributeError as e:
        print("прямо змінити баланс не можна:", e)
    print("repr:", repr(acc))
