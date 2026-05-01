# Experiment 8 - Website Hacking Detection and Identifying Hacker Machine

---

## Aim / Objective
To design and implement Python and Java programs to analyze web server log files, detect hacking attempts based on repeated failed login counts, and identify the hacker's machine by its IP address.

---

## Theory / Background
Website hacking commonly involves brute force attacks where an attacker tries many username/password combinations from the same IP address. Web server logs record every access attempt with the client IP, action performed, and result (success or failed). By counting failed login attempts per IP address, investigators can identify attacker machines — an IP with more than 3 failed attempts is flagged as a possible hacker. Server logs are treated as digital evidence in cybercrime investigations. Python dictionaries and Java HashMaps are used to count occurrences per IP efficiently. A threshold value (3 in this experiment) determines when an IP is considered suspicious, balancing sensitivity and false positives.

---

## Main Code (Python)

```python
LOGFILE = "serverlog.txt"
THRESHOLD = 3

with open(LOGFILE, "r") as f:
    lines = [l.strip() for l in f if l.strip()]

ip_failed, ip_success = {}, {}
for line in lines:
    parts = line.split()
    if len(parts) < 3: continue
    ip, action = parts[0], parts[2]
    if action == "failed":
        ip_failed[ip] = ip_failed.get(ip, 0) + 1
    elif action == "success":
        ip_success[ip] = ip_success.get(ip, 0) + 1

for ip in sorted(set(ip_failed) | set(ip_success)):
    f = ip_failed.get(ip, 0)
    s = ip_success.get(ip, 0)
    verdict = "-> Possible Hacker Machine" if f > THRESHOLD else "Normal"
    print(f"{ip:<20} Failed:{f}  Success:{s}  {verdict}")
```

**Run Python:** `python hacker_detect.py`
**Run Java:** `java HackerDetection`

---

## Observations & Data

| IP Address    | Failed | Success | Verdict                    |
|---------------|--------|---------|----------------------------|
| 192.168.1.10  | 5      | 0       | -> Possible Hacker Machine |
| 192.168.1.22  | 5      | 0       | -> Possible Hacker Machine |
| 192.168.1.5   | 0      | 1       | Normal                     |
| 192.168.1.6   | 0      | 1       | Normal                     |
| 192.168.1.7   | 1      | 0       | Normal                     |
| 192.168.1.30  | 0      | 1       | Normal                     |

- Total log entries: 14 | Hacker machines identified: 2

---

## Results
Hacker machines were successfully identified using server log analysis in both Python and Java. 2 IP addresses (192.168.1.10 and 192.168.1.22) were flagged as possible hacker machines with 5 failed login attempts each, exceeding the threshold of 3. Both Python and Java programs produced identical correct output, confirming the effectiveness of automated log analysis for detecting brute force attacks.
