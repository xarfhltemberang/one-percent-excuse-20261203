import os

LINE = "I'm at 1%: just enough power left to enjoy watching you panic, none left to help."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
