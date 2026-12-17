import os

LINE = (
    "Sweetie, the church ladies think I pray the rosary at bingo, but "
    "I'm counting which of their husbands still has teeth."
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
