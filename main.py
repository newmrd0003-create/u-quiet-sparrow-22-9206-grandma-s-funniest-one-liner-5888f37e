"""Grandma's Funniest One-Liner entry for make.fun: writes entry.txt (117 chars, under the 120 cap)."""

import os

ENTRY = "Honey, I hid $20 in your coat. If you've already washed it, congratulations — you're laundering money. Love, Grandma"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
