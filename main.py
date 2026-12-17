import os

LINE = (
    "Honey, I faked my funeral rehearsal to see who'd cry. "
    "Your uncle brought a realtor. Out of the will. -Grandma"
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
