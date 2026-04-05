# Experiment 8 - Website Hacking Detection and Identifying Hacker Machine

## What This Does
Analyzes web server log files to detect hacking attempts and identify the attacker's machine by IP address. An IP with more than 3 failed login attempts is flagged as a possible hacker machine. Available in both Python and Java.

## How It Works
- Reads `serverlog.txt` line by line
- Extracts the IP address and login status from each line
- Counts failed and successful logins per IP
- Any IP with more than 3 failed attempts is flagged as `Possible Hacker Machine`
- Prints a full table and a summary of suspicious IPs

## How to Run

### Python Version
```powershell
python hacker_detect.py
```

### Java Version
```powershell
cd d:\df-lab\Digital_Forensics_Lab\Experiment_08_Website_Hacking_Detect
java HackerDetection
```

## Expected Output
- Table showing each IP with failed count, success count, and verdict
- 192.168.1.10 → Possible Hacker Machine (5 failed attempts)
- 192.168.1.22 → Possible Hacker Machine (5 failed attempts)
- Other IPs → Normal

## Files Included
- `hacker_detect.py` — Python analysis script
- `HackerDetection.java` — Java analysis program
- `serverlog.txt` — Sample server log with 14 entries

## Log File Format
Each line in serverlog.txt follows this format:
```
<IP_ADDRESS> login <failed|success>
```

## Key Concepts
- Brute Force Attack — attacker tries many passwords from the same IP
- Server Log Analysis — examining access logs to find attack patterns
- Threshold Detection — flagging IPs that exceed a set number of failures
- Digital Evidence — server logs are treated as evidence in cyber investigations
