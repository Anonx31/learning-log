# Read server.log, count FAILED attempts per IP, write report.txt.

def count_failures_by_ip(filename="server.log"):
    """Return dict {ip: fail_count} based on FAILED lines in the log."""
    try:
        failures = {}
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) != 2:
                    continue
                ip, status = parts[0].strip(), parts[1].strip()
                if status.upper() == "FAILED":
                    failures[ip] = failures.get(ip, 0) + 1
        return failures
    except FileNotFoundError:
        print(f"⚠️ Log file '{filename}' not found. Run mini_log.py first.")
        return None


def write_report(failures, filename="report.txt"):
    """Write a sorted summary of failures per IP to a file."""
    lines = []
    lines.append("=" * 40)
    lines.append(f"{'FAILED ATTEMPTS PER IP':^40}")
    lines.append("=" * 40)

    if not failures:
        lines.append("No failed attempts 🎉")
    else:
        sorted_failures = sorted(failures.items(), key=lambda x: x[1], reverse=True)
        for ip, count in sorted_failures:
            lines.append(f"{ip:<20} : {count} failed attempt(s)")
        lines.append("-" * 40)
        lines.append(f"Total failed attempts: {sum(failures.values())}")

    lines.append("=" * 40)
    report_text = "\n".join(lines)

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report_text + "\n")

    print(report_text)
    print(f"\n✅ Report saved to '{filename}'")


def main():
    failures = count_failures_by_ip()
    if failures is not None:
        write_report(failures)


if __name__ == "__main__":
    main()