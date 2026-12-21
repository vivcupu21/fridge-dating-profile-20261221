"""Write one fridge-authored dating profile line to the output folder."""

import os

LINE = (
    "We've lived together six years, so trust me: he's loyal, "
    "emotionally available, and keeping a mystery Tupperware from "
    "March, four open ketchups, and salad bought weekly to watch it die."
)


def check(line):
    """Mirror the competition gate: one non-blank line, 1-200 characters."""
    if not 1 <= len(line) <= 200 or not line.strip() or "\n" in line:
        raise ValueError("entry line fails the 1-200 character single-line gate")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
