"""Задача 13.4. Дописування рядка в журнал із позначкою часу (режим "a").

Режим "a" відкриває файл для дописування: існуючий вміст не змінюється, новий рядок додається
в кінець, а якщо файлу немає - він створюється.
Обробка помилок: FileNotFoundError (каталогу немає) і ValueError (повідомлення містить
переведення рядка і зламало б формат "один запис - один рядок") - окремими except.
Запуск: python 13.4.py
"""
from datetime import datetime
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


def append_log(path, message, now=None):
    """Дописує в кінець журналу рядок "РРРР-ММ-ДД ГГ:ХХ:СС повідомлення".

    Параметри:
        path (Path | str): шлях до журналу (UTF-8).
        message (str): текст повідомлення без переведення рядка.
        now (datetime | None): час запису; None - поточний час (параметр потрібен для тестів).

    Повертає:
        dict: "line" (записаний рядок без \n або None) та "error" (None, якщо все гаразд).
    """
    if now is None:
        now = datetime.now()
    try:
        if "\n" in message or "\r" in message:
            raise ValueError("повідомлення не має містити переведення рядка")
        line = f"{now:%Y-%m-%d %H:%M:%S} {message}"
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except FileNotFoundError:
        return {"line": None, "error": f"не вдалося записати, шлях не існує: {path}"}
    except ValueError as e:
        return {"line": None, "error": f"некоректні дані: {e}"}
    return {"line": line, "error": None}


def read_log(path):
    """Читає журнал і повертає його рядки.

    Параметри:
        path (Path | str): шлях до журналу (UTF-8).

    Повертає:
        dict: "lines" (список рядків без \n або None) та "error".
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return {"lines": f.read().splitlines(), "error": None}
    except FileNotFoundError:
        return {"lines": None, "error": f"файл не знайдено: {path}"}
    except ValueError as e:
        return {"lines": None, "error": f"некоректні дані: {e}"}


def run_tests():
    t = datetime(2026, 12, 20, 10, 30, 5)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        log = tmp / "log.txt"
        write_text(log, "перший запис\n")
        r = append_log(log, "запуск програми", t)
        assert r == {"line": "2026-12-20 10:30:05 запуск програми", "error": None}
        append_log(log, "ще один запис", datetime(2026, 12, 20, 10, 31, 0))
        # попередній вміст не втрачено, нові записи додано в кінець
        assert read_log(log)["lines"] == [
            "перший запис",
            "2026-12-20 10:30:05 запуск програми",
            "2026-12-20 10:31:00 ще один запис",
        ]
        # файл, якого не було, створюється
        new = tmp / "new.txt"
        assert append_log(new, "старт", t)["error"] is None
        assert read_text(new) == "2026-12-20 10:30:05 старт\n"
        # поточний час за замовчуванням
        assert append_log(new, "без now")["line"].endswith(" без now")
        assert len(read_log(new)["lines"]) == 2
        # помилки: переведення рядка в повідомленні; немає каталогу; немає файлу для читання
        before = read_text(log)
        r = append_log(log, "рядок1\nрядок2", t)
        assert r["error"].startswith("некоректні дані") and r["line"] is None
        assert read_text(log) == before                              # журнал не змінено
        assert append_log(tmp / "немає_каталогу" / "log.txt", "x", t)["error"].startswith("не вдалося записати")
        assert read_log(tmp / "немає.txt")["error"].startswith("файл не знайдено")


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    log = DEMO_DIR / "log.txt"
    before = read_log(log)["lines"] or []
    print(f"до запису: {len(before)} рядків")
    print("записано:", append_log(log, "запуск програми 13.4")["line"])
    after = read_log(log)["lines"]
    print(f"після запису: {len(after)} рядків; попередні записи збережено: {after[:len(before)] == before}")
    for line in after[-3:]:
        print("  ", line)
