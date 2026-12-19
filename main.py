"""Database Divorce: a three-word outage alert with its reason."""
import os

LINE = (
    "Database filed divorce (it kept the house, the kids, "
    "and every last one of our connection strings)."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
