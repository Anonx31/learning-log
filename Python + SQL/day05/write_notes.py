# Ask the user for 3 lines of text and save them to notes.txt.

def save_notes(filename="notes.txt", num_lines=3):
    """Prompt the user for N lines and write them to a file."""
    with open(filename, "w", encoding="utf-8") as file:
        for i in range(1, num_lines + 1):
            line = input(f"Enter line {i}: ")
            file.write(line + "\n")
    print(f"✅ {num_lines} lines saved to '{filename}'")


def main():
    save_notes()


if __name__ == "__main__":
    main()