"""Entry for make.fun's "Standup Alibi Sprint".

Writes one sentence (at most 180 characters) to /output/entry.txt:
an excuse for missing the morning standup meeting — a toddler
renamed the 9am meeting "snack time". Standard library only;
deterministic.
"""

import os

LINE = (
    "Sorry I missed standup — my toddler renamed my 9am meeting "
    "'snack time' and, in fairness to the calendar, she was right."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate() -> None:
    """Enforce the competition limits for the entry line.

    The scorer accepts 1..180 characters forming exactly one sentence
    on a single line, with no stray surrounding whitespace. Raises
    AssertionError with a specific message when any limit is violated.
    """
    assert 1 <= len(LINE) <= 180, (
        f"entry must be 1..180 characters, got {len(LINE)}"
    )
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "entry must be exactly one sentence ending in a period"
    )
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"


def main() -> None:
    validate()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what the grader will read: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
