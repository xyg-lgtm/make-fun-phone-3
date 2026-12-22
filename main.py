from pathlib import Path


def main():
    entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    print("Your Phone at 3%: A One-Line Comedy Contest")
    print("A brief retreat courtesy of Low Power Mode")
    print(entry, end="")

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry, encoding="utf-8")
    except OSError as error:
        print(f"Warning: Could not write {output}: {error}")


if __name__ == "__main__":
    main()
