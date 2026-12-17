"""Write one two-hours-late excuse text to the entry file.

Under 25 words, addressed to the boss, with the panic every
oversleeper knows: the five-more-minutes negotiation, escalated
until the pillow has legal representation.
"""

import os

OPENING = "Boss, I'm two hours late: my alarm went off, "
ESCALATION = "I negotiated five more minutes, and my pillow retained legal counsel."
# 114 characters, 20 words: inside the 180 cap and 25-word limit.
LINE = OPENING + ESCALATION


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
