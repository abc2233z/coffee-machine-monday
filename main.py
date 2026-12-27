"""Write the coffee machine's Monday excuse to /output/entry.txt.

The bounty gate is exactly one line of at most 160 characters, in the
machine's own voice, for dragging its feet on a Monday morning. The
assertions in main() enforce that gate locally so a future edit to LINE
cannot silently break the entry.
"""

import os

LINE = (
    "I sat all weekend in Friday's cold grounds; this Monday I'm not slow, "
    "I'm still negotiating with my boiler over who has to wake up first."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
