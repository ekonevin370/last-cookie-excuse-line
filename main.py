import os

LINE = "I ate the last Christmas cookie and left the crumbs as evidence it died happy, doing quality control."

assert 1 <= len(LINE) <= 120 and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
