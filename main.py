"""Print the contest title and the original entry from entry.txt."""

from pathlib import Path

TITLE = "Your Phone at 3%"


def main() -> None:
    entry = Path(__file__).with_name("entry.txt").read_bytes()
    print(TITLE)
    print("-" * len(TITLE))
    print(entry.decode("utf-8"), end="")


if __name__ == "__main__":
    main()
