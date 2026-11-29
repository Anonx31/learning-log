# Day 09: SQL Queries on Log Data

## What I Did
- Wrote SQL queries and ran them from Python on the events table
- Failed logins per IP (GROUP BY, ORDER BY)
- IPs with more than a set number of failures (HAVING)
- Failed logins per user
- Failed logins per hour of the day

## Concepts Practiced
- GROUP BY with COUNT
- HAVING versus WHERE
- ORDER BY and LIMIT
- Reading query results in Python (fetchall)

## What I Learned
- How GROUP BY turns thousands of rows into a short summary, like failed logins per IP.
- The difference between WHERE (filters rows) and HAVING (filters groups).
- How to run SQL from Python and use the results in my program.