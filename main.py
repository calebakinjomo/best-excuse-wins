#!/usr/bin/env python3
"""Best Excuse Wins — writes one sharp excuse for missing a deadline.

The line is hard-coded: the program is deterministic and produces
byte-identical output on every run.
"""

LINE = "I finished it on time — in my head, which unfortunately has no submit button."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
