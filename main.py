#!/usr/bin/env python3
"""The Honest Excuse — one line for the boss."""

LINE = (
    "Honestly, I finished it in my head on Tuesday and I've been "
    "counting that as progress ever since."
)


def main() -> None:
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
