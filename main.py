import os

LINE = (
    "Dear, the doctor said walk 10,000 steps, so I hid the TV remote "
    "in the attic and let your grandpa do my cardio."
)

assert 1 <= len(LINE) <= 120, len(LINE)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
