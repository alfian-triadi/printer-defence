"""The Printer's Defence: one line, written to /output/entry.txt for the judge.

The printer's own excuse for jamming: it was not a malfunction, it was
the one break in the office that everyone respects. Short, plain, and
told from the printer's side of the paper tray.
"""

import os

LINE = (
    "I didn't jam; I was just taking the only break "
    "anyone in this office respects."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
