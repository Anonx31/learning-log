# Count lines and words in a user-specified file.

def count_lines_words(filename):
    """Return (line_count, word_count) for a file, or None if missing."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            line_count = 0
            word_count = 0
            for line in file:
                line_count += 1
                word_count += len(line.split())
        return line_count, word_count
    except FileNotFoundError:
        print(f"⚠️ File '{filename}' not found.")
        return None


def main():
    filename = input("Enter file name: ").strip()
    if not filename:
        filename = "notes.txt"

    result = count_lines_words(filename)
    if result is not None:
        lines, words = result
        print(f"\n📄 '{filename}'")
        print(f"Lines : {lines}")
        print(f"Words : {words}")


if __name__ == "__main__":
    main()