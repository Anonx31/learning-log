# Create server.log with IP,STATUS entries and count FAILED lines.

def create_log(filename="server.log"):
    """Write sample log lines to the file (overwrites existing)."""
    entries = [
        "10.0.0.5,FAILED",
        "10.0.0.7,SUCCESS",
        "10.0.0.5,FAILED",
        "192.168.1.10,SUCCESS",
        "10.0.0.5,FAILED",
        "192.168.1.10,FAILED",
        "10.0.0.9,SUCCESS",
        "10.0.0.7,FAILED",
    ]
    with open(filename, "w", encoding="utf-8") as file:
        for entry in entries:
            file.write(entry + "\n")
    print(f"✅ Log file '{filename}' created with {len(entries)} entries.")


def count_failed(filename="server.log"):
    """Return the number of lines whose status is FAILED."""
    try:
        failed_count = 0
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) == 2 and parts[1].upper() == "FAILED":
                    failed_count += 1
        return failed_count
    except FileNotFoundError:
        print(f"⚠️ File '{filename}' not found.")
        return None


def main():
    create_log()
    failed = count_failed()
    if failed is not None:
        print(f"❌ FAILED attempts: {failed}")


if __name__ == "__main__":
    main()