import json
import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit("Укажите путь к файлу JSONL.")

path = Path(sys.argv[1])
checked = 0

with path.open(encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        row = json.loads(line)
        text = row["text"]

        for span in row["spans"]:
            start = span["start"]
            end = span["end"]
            location = f"Строка {line_number}, запись {row['id']}"

            if type(start) is not int or type(end) is not int:
                raise SystemExit(f"{location}. Границы должны быть целыми числами.")
            if not 0 <= start < end <= len(text):
                raise SystemExit(f"{location}. Неверный диапозон [{start}, {end}].")

            actual = text[start:end]
            if actual != span["quote"]:
                raise SystemExit(
                    f"{location}. Срез {actual!r} отличается от цитаты {span['quote']!r}."
                )

        checked += 1

print(f"Проверка завершена. Записей {checked}.")
