#!/usr/bin/env python3
"""One-line excuse from a resentful toaster."""

LINE = (
    "I popped it up golden, you slammed my lever again muttering "
    "'not brown enough,' so I accepted the challenge and served the "
    "charcoal you ordered twice."
)


def main() -> None:
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
