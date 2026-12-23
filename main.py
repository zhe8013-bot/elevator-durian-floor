import os

LINE = "I stopped between 8 and 9 because Mr. Chen was boarding with another durian, and after last Tuesday, even I have a floor I won't cross."

assert 1 <= len(LINE) <= 160
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
