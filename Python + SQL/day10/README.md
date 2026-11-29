# Day 10: Detecting Suspicious IPs

## What I Did
- Added a failed-login threshold that can be changed in one variable
- Flagged IPs whose failed logins pass the threshold
- Printed an alert for each flagged IP with its count and the users it tried

## Concepts Practiced
- Constants and configuration variables
- Combining SQL queries with Python logic
- Formatting clear alert output

## What I Learned
- How a simple threshold rule can find suspicious behaviour in logs, which is a basic idea behind real security monitoring.
- Why settings like the threshold belong in one variable at the top of the file, so they are easy to change.
- That a threshold needs tuning, because a limit that is too low flags normal users.