"""Write one excuse for a missed deadline to /output/entry.txt."""

import os

LINE = "I finished the report at 11:57, then my laptop updated itself and the deadline left without me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
