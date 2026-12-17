import os

LINE = (
    "Honey, I accidentally liked my ex from 1962 on Facebook, so I "
    "told your grandpa it was a prayer request. -Grandma"
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
