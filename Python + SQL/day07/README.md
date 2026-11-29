# Day 07: Log Parsing

## What I Did
- Wrote `log_parser.py` in the Log Analyzer project
- Parsed log events into Python dictionaries
- Printed a summary: total, successful and failed events, unique IPs and bad lines

## Concepts Practiced
- Splitting strings with split() and strip()
- Returning dictionaries from functions
- Handling bad input and missing files
- Sets for unique values
- The `if __name__ == "__main__"` pattern

## What I Learned
- How to turn raw text log lines into structured data that Python can count and analyse.
- Why functions should handle bad input safely, so one broken line does not crash the whole program.
- How sets give unique values, which I used to count the distinct IP addresses.