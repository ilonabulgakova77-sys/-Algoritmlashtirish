"""Задача 13.3. Таблиця квадратів і кубів від 1 до n у файлі, вирівняна стовпцями.

Обробка помилок: FileNotFoundError (каталогу для файлу не існує) і ValueError (n < 1)
- окремими except; функції повертають словники з полем "error".
Ширина стовпців обчислюється за найбільшим значенням, тому таблиця вирівняна для будь-якого n.
Запуск: python 13.3.py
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


def write_powers_table(path, n):
    """Записує у файл таблицю n, n^2, n^3 для чисел від 1 до n (стовпці вирівняно вправо).

    Параметри:
        path (Path | str): шлях до вихідного файлу (UTF-8, перезаписується).
        n (int): верхня межа таблиці, n >= 1.

    Повертає:
        dict: "rows" (кількість записаних рядків даних) та "error" (None, якщо все гаразд).
    """
    try:
        if n < 1:
            raise ValueError("n має бути >= 1")
        w1 = max(len("n"), len(str(n)))
        w2 = max(len("n^2"), len(str(n ** 2)))
        w3 = max(len("n^3"), len(str(n ** 3)))
        lines = [f"{'n':>{w1}}  {'n^2':>{w2}}  {'n^3':>{w3}}"]
        for i in range(1, n + 1):
            lines.append(f"{i:>{w1}}  {i ** 2:>{w2}}  {i ** 3:>{w3}}")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    except FileNotFoundError:
        return {"rows": 0, "error": f"не вдалося записати, шлях не існує: {path}"}
    except ValueError as e:
        return {"rows": 0, "error": f"некоректні дані: {e}"}
    return {"rows": n, "error": None}


def read_table(path):
    """Читає файл із таблицею.

    Параметри:
        path (Path | str): шлях до файлу в UTF-8.

    Повертає:
        dict: "text" (вміст файлу або None) та "error".
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return {"text": f.read(), "error": None}
    except FileNotFoundError:
        return {"text": None, "error": f"файл не знайдено: {path}"}
    except ValueError as e:
        return {"text": None, "error": f"некоректні дані: {e}"}


def run_tests():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        path = tmp / "table.txt"
        assert write_powers_table(path, 3) == {"rows": 3, "error": None}
        assert read_text(path) == "n  n^2  n^3\n1    1    1\n2    4    8\n3    9   27\n"
        assert write_powers_table(path, 1)["rows"] == 1
        assert read_text(path) == "n  n^2  n^3\n1    1    1\n"       # старий вміст перезаписано

        write_powers_table(path, 10)                                # ширина стовпців зростає
        lines = read_text(path).splitlines()
        assert lines[0] == " n  n^2   n^3"
        assert lines[1] == " 1    1     1"
        assert lines[10] == "10  100  1000"
        assert len(set(len(line) for line in lines)) == 1          # усі рядки однакової довжини

        assert read_table(path)["text"] == read_text(path)
        # помилки
        assert write_powers_table(tmp / "x.txt", 0)["error"].startswith("некоректні дані")
        assert write_powers_table(tmp / "x.txt", -4)["rows"] == 0
        assert not (tmp / "x.txt").exists()                         # при n < 1 файл не створюється
        r = write_powers_table(tmp / "немає_каталогу" / "t.txt", 3)
        assert r["error"].startswith("не вдалося записати") and r["rows"] == 0
        assert read_table(tmp / "немає.txt")["error"].startswith("файл не знайдено")


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    path = DEMO_DIR / "table.txt"
    print(write_powers_table(path, 10))
    print(read_table(path)["text"], end="")
    print(write_powers_table(DEMO_DIR / "немає_каталогу" / "t.txt", 5)["error"])
