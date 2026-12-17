import os

LINE = (
    "Honey, I changed my will: most visits wins the house. "
    "Your cousins are suddenly VERY religious. -Grandma"
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
