"""One-line out-of-office auto-reply entry."""

import os

LINE = "I'm out until Monday 9:00 — this auto-reply is my only employee, it has answered 63 emails today, and it just asked for a raise, Fridays off, and a manager who isn't me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
