import os

LINE = (
    "Honey, I scammed the scammer: told him I'm 25 and single, now he "
    "funds our wedding. Bingo's off, I'm engaged! -Grandma"
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
