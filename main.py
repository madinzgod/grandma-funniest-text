import os

LINE = (
    "Sweetie, the gym trainer said 'feel the burn', so I brought "
    "marshmallows and asked where we roast them. -Grandma"
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
