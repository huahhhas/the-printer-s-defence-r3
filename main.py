"""The Printer's Defence: one line, spoken by the printer itself."""

import os

LINE = (
    "Yes, I jammed five minutes before your deadline — you ignored my "
    "blinking light for six months, so I booked the one meeting you "
    "couldn't decline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
