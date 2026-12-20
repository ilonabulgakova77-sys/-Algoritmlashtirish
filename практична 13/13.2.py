"""Задача 13.2. Кількість рядків, слів і символів у файлі (аналог wc).

Обробка помилок: FileNotFoundError і ValueError (зокрема UnicodeDecodeError для не-UTF-8
файлу) - окремими except; функція повертає словник із полем "error".
Рядки - len(text.splitlines()), слова - частини між пробільними символами, символи - літери,
а не байти (як wc -m).
Запуск: python 13.2.py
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


def count_wc(path):
    """Підраховує кількість рядків, слів і символів у текстовому файлі.

    Параметри:
        path (Path | str): шлях до текстового файлу в UTF-8.

    Повертає:
        dict: "lines", "words", "chars" та "error" (None, якщо все гаразд; при помилці
            лічильники дорівнюють None).
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        return {"lines": None, "words": None, "chars": None, "error": f"файл не знайдено: {path}"}
    except ValueError as e:
        return {"lines": None, "words": None, "chars": None, "error": f"некоректні дані: {e}"}
    return {"lines": len(text.splitlines()), "words": len(text.split()), "chars": len(text), "error": None}


def run_tests():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        prepare_demo(tmp)
        assert count_wc(tmp / "text.txt") == {"lines": 3, "words": 15, "chars": 108, "error": None}

        write_text(tmp / "a.txt", "a b\nc\n")
        assert count_wc(tmp / "a.txt") == {"lines": 2, "words": 3, "chars": 6, "error": None}
        write_text(tmp / "no_newline.txt", "один два")              # без кінцевого переведення рядка
        assert count_wc(tmp / "no_newline.txt") == {"lines": 1, "words": 2, "chars": 8, "error": None}
        write_text(tmp / "blank.txt", "a\n\nb\n")                   # порожній рядок рахується
        assert count_wc(tmp / "blank.txt")["lines"] == 3
        write_text(tmp / "empty.txt", "")
        assert count_wc(tmp / "empty.txt") == {"lines": 0, "words": 0, "chars": 0, "error": None}

        assert count_wc(tmp / "немає.txt")["error"].startswith("файл не знайдено")
        with open(tmp / "binary.txt", "wb") as f:
            f.write(b"\xff\xfe\x00")
        r = count_wc(tmp / "binary.txt")
        assert r["error"].startswith("некоректні дані") and r["lines"] is None


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    r = count_wc(DEMO_DIR / "text.txt")
    print(f"text.txt: рядків {r['lines']}, слів {r['words']}, символів {r['chars']}")
    print("немає.txt:", count_wc(DEMO_DIR / "немає.txt")["error"])
