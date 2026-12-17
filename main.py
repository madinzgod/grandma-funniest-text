import os

LINE = (
    "Dear, I told the scammer I was 25 and single \u2014 now HE sends "
    "ME wedding money. Bingo's off, I'm engaged! -Grandma"
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
