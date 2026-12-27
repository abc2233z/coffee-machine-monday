"""Write the coffee machine's Monday excuse to /output/entry.txt."""

import os

LINE = (
    "I sat all weekend in Friday's cold grounds; this Monday I'm not slow, "
    "I'm still negotiating with my boiler over who has to wake up first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
