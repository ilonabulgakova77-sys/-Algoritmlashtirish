"""Задача 13.10. Сума коректних чисел файлу з "сміттям" і позиції помилкових токенів.

Кожен токен (відокремлений пробільними символами) перетворюється окремо: ValueError на одному
токені не зупиняє обробку, а лише додає його позицію до списку помилок. Позиції 1-based і
наскрізні по всьому файлу (останній токен у кількох рядках продовжує нумерацію).
FileNotFoundError і ValueError (не UTF-8) на рівні файлу теж не "обривають" функцію:
вони повертаються як повідомлення в полі "error".
Запуск: python 13.10.py
"""
from pathlib import Path
import tempfile


# ---------------------------------------------------------------- підготовка demo/
DEMO_DIR = Path(__file__).resolve().parent / "demo"

DEMO_FILES = {
    "numbers.txt": "10 -3 7 0 25 -8 14\n",
    "text.txt": (
        "Алгоритм — це послідовність дій.\n"
        "Програма записує алгоритм мовою Python.\n"
        "Файли зберігають дані між запусками.\n"
    ),
    "students.csv": "прізвище,бал\nШевченко,92\nКоваль,74\nБондар,92\nТкач,58\n",
    "broken.txt": "10 abc 7 3.5 25 -- 14\n",  # навмисно зіпсований
}


def prepare_demo(folder=DEMO_DIR):
    """Створює папку demo/ з тестовими файлами (існуючі файли перезаписуються).

    Параметри:
        folder (Path | str): папка, у якій створюються файли.

    Повертає:
        list[Path]: шляхи створених файлів.
    """
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    created = []
    for name, content in DEMO_FILES.items():
        path = folder / name
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        created.append(path)
    return created

def write_text(path, text):
    """Записує текст у файл (допоміжна функція для тестів)."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def read_text(path):
    """Читає текст із файлу (допоміжна функція для тестів)."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def sum_valid_numbers(path, number_type=int):
    """Сумує коректні числа файлу й повертає позиції помилкових токенів.

    Параметри:
        path (Path | str): шлях до файлу в UTF-8 (токени через пробіли/рядки).
        number_type (type): int (за замовчуванням: "3.5" - помилковий токен) або float.

    Повертає:
        dict: "sum" (сума коректних чисел; 0, якщо їх немає), "bad_positions" (список
            1-based номерів помилкових токенів) та "error" (помилка файлу або None).
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            tokens = f.read().split()
    except FileNotFoundError:
        return {"sum": 0, "bad_positions": [], "error": f"файл не знайдено: {path}"}
    except ValueError as e:
        return {"sum": 0, "bad_positions": [], "error": f"некоректні дані: {e}"}
    total = 0
    bad_positions = []
    for position, token in enumerate(tokens, start=1):
        try:
            total += number_type(token)
        except ValueError:
            bad_positions.append(position)
    return {"sum": total, "bad_positions": bad_positions, "error": None}


def run_tests():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        prepare_demo(tmp)
        broken = tmp / "broken.txt"          # 10 abc 7 3.5 25 -- 14
        assert sum_valid_numbers(broken) == {"sum": 56, "bad_positions": [2, 4, 6], "error": None}
        # якщо дробові числа вважати коректними, "3.5" перестає бути помилковим токеном
        assert sum_valid_numbers(broken, float) == {"sum": 59.5, "bad_positions": [2, 6], "error": None}
        # чистий файл
        assert sum_valid_numbers(tmp / "numbers.txt") == {"sum": 45, "bad_positions": [], "error": None}

        # нумерація наскрізна по рядках
        write_text(tmp / "multi.txt", "1 2\nz 4\n")
        assert sum_valid_numbers(tmp / "multi.txt") == {"sum": 7, "bad_positions": [3], "error": None}
        # усі токени погані; порожній файл
        write_text(tmp / "bad.txt", "x y")
        assert sum_valid_numbers(tmp / "bad.txt") == {"sum": 0, "bad_positions": [1, 2], "error": None}
        write_text(tmp / "empty.txt", "")
        assert sum_valid_numbers(tmp / "empty.txt") == {"sum": 0, "bad_positions": [], "error": None}
        # від'ємні та знак плюс
        write_text(tmp / "signs.txt", "-3 +4 - 5")
        assert sum_valid_numbers(tmp / "signs.txt") == {"sum": 6, "bad_positions": [3], "error": None}

        # помилки файлу не перериває роботу: повертається повідомлення
        r = sum_valid_numbers(tmp / "немає.txt")
        assert r["error"].startswith("файл не знайдено") and r["sum"] == 0 and r["bad_positions"] == []
        with open(tmp / "binary.txt", "wb") as f:
            f.write(b"\xff\xfe\x00")
        assert sum_valid_numbers(tmp / "binary.txt")["error"].startswith("некоректні дані")


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    r = sum_valid_numbers(DEMO_DIR / "broken.txt")
    print(f"broken.txt (цілі): сума коректних = {r['sum']}, помилкові токени на позиціях {r['bad_positions']}")
    r = sum_valid_numbers(DEMO_DIR / "broken.txt", float)
    print(f"broken.txt (дробові): сума = {r['sum']}, помилкові токени на позиціях {r['bad_positions']}")
    print("немає.txt:", sum_valid_numbers(DEMO_DIR / "немає.txt")["error"])
