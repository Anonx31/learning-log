# Read notes.txt and print each line with its line number.

def read_notes(filename="notes.txt"):
    """Read a file and print each line prefixed with its line number."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            count = 0
            for number, line in enumerate(file, start=1):
                print(f"{number}: {line.rstrip('\n')}")
                count += 1
            if count == 0:
                print("📄 File is empty.")
            else:
                print(f"\nTotal lines: {count}")
    except FileNotFoundError:
        print(f"⚠️ File '{filename}' not found. Please run write_notes.py first.")


def main():
    read_notes()


if __name__ == "__main__":
    main()