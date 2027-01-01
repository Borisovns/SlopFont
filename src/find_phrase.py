from pathlib import Path


def is_word_char(char):
    return char.isalnum() or char == "_"


def find_phrases(text, phrases):
    matches = []
    search_text = text.lower()

    for phrase in phrases:
        if phrase == "":
            continue

        start = search_text.find(phrase)
        while start != -1:
            end = start + len(phrase)
            left_boundary = start == 0 or not is_word_char(text[start - 1])
            right_boundary = end == len(text) or not is_word_char(text[end])

            if left_boundary and right_boundary:
                matches.append([start, end, text[start:end]])

            start = search_text.find(phrase, start + 1)

    return matches


if __name__ == "__main__":
    text = "Важно отметить, что сроки изменились. Стоит отметиться на входе. Нужно отметить перенос. Подвести итог пора"
    rules_path = Path(__file__).with_name("phrases.txt")

    for line in rules_path.read_text(
        encoding="utf-8",
    ).splitlines():
        if line.strip() == "":
            continue

        rule_id, phrase = line.split("=", 1)
        for start, end, quote in find_phrases(text, [phrase.strip()]):
            print(f"[{start}, {end}), {quote} · {rule_id.strip()}]")
