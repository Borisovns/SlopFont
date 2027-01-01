from src.find_phrase import find_phrases

phrase = "важно отметить"

positive = find_phrases("Важно отметить перенос", [phrase])
assert positive == [[0, 14, "Важно отметить"]]

negative = find_phrases("Важно отметиться на входе.", [phrase])
assert negative == []

print("Проверки прошли")


phrase2 = "стоит отметить"

positive2 = find_phrases("Стоит отметить что так работает", [phrase2])
assert positive2 == [[0, 14, "Стоит отметить"]]

negative2 = find_phrases("Стоит отметиться на входе.", [phrase2])
assert negative2 == []

print("Проверки прошли2")
