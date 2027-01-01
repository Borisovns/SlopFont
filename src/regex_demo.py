import re

text = "Важно отметить, что сроки изменились. Стоит отметить перенос. Важно отметиться на входе. Нужно отметить, что план обновили"

exact_pattern = r"\bважно отметить\b"
variants_pattern = r"\bважно отметить\b|\bстоит отметить\b|\bнужно отметить\b"

print(re.findall(exact_pattern, text, flags=re.IGNORECASE))
print(re.findall(variants_pattern, text, flags=re.IGNORECASE))