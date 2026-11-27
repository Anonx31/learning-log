# Day 08: Failed Logins and SQLite Database

## What I Did
- Counted failed login attempts per IP address with a dictionary
- Printed the top 5 IPs by failed attempts
- Created `database.py` with an `events` table in SQLite
- Inserted the parsed events into the database

## Concepts Practiced
- Counting with dictionaries
- Sorting dictionary results
- The `sqlite3` module: connect, create table, insert, commit
- Avoiding duplicate inserts when a script runs twice

## What I Learned
- How the dictionary counting pattern from earlier days applies to real log data.
- How to create a database and a table from Python and store events in it.
- Why a program should be safe to run more than once without duplicating data.