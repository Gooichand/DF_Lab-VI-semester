# Experiment 7 - Wireless Attack Investigation using Multicore Programming

---

## Aim / Objective
To design and implement a Python program using multicore (multithreading) programming to analyze wireless network log entries in parallel and detect suspicious wireless activities such as failed logins, unknown MAC addresses, unauthorized devices, and deauthentication flood attacks.

---

## Theory / Background
Wireless networks are vulnerable to attacks like brute force login attempts, MAC address spoofing, rogue access points, and deauthentication floods. Wireless logs record device connections, login attempts, MAC addresses, and network events. Multicore programming using Python's `threading` module allows multiple log entries to be analyzed simultaneously on different CPU cores, reducing analysis time significantly. Each thread independently checks its log entry for suspicious keywords. A `Lock` ensures thread-safe console output. Suspicious indicators include: `failed` (brute force), `unknown` (MAC spoofing), `unauthorized` (rogue device), `flood` (DoS attack), and `multiple` (repeated attempts). Parallel execution is proven by the varying order of thread output on each run.

---

## Main Code

```python
import threading, time

LOGS = [
    {"id": 1, "entry": "Device connected from 192.168.1.2 (MAC: AA:BB:CC:DD:EE:01)"},
    {"id": 2, "entry": "Failed login attempt from 192.168.1.50"},
    {"id": 3, "entry": "Unknown MAC detected: FF:FF:FF:FF:FF:FF"},
    {"id": 4, "entry": "Normal traffic from 192.168.1.10"},
    {"id": 5, "entry": "Multiple failed attempts from 10.0.0.99"},
    {"id": 6, "entry": "Unauthorized device detected on SSID: LabWiFi"},
    {"id": 7, "entry": "Deauthentication flood detected"},
    {"id": 8, "entry": "Normal traffic from 192.168.1.15"},
]

KEYWORDS = ["failed", "unknown", "unauthorized", "flood", "multiple"]
lock = threading.Lock()

def analyze_log(log):
    time.sleep(0.2)
    suspicious = any(kw in log["entry"].lower() for kw in KEYWORDS)
    with lock:
        status = "[!] SUSPICIOUS" if suspicious else "[OK] Normal"
        print(f"[Thread-{threading.current_thread().name}] Log #{log['id']}: {status}")
        if suspicious:
            print(f"     Entry: {log['entry']}")

threads = [threading.Thread(target=analyze_log, args=(log,), name=str(log["id"])) for log in LOGS]
for t in threads: t.start()
for t in threads: t.join()
print("Wireless Investigation Completed Successfully.")
```

**Run:** `python wireless_attack.py`

---

## Observations & Data

| Log # | Entry                                          | Status         |
|-------|------------------------------------------------|----------------|
| 1     | Device connected from 192.168.1.2             | [OK] Normal    |
| 2     | Failed login attempt from 192.168.1.50        | [!] SUSPICIOUS |
| 3     | Unknown MAC detected: FF:FF:FF:FF:FF:FF       | [!] SUSPICIOUS |
| 4     | Normal traffic from 192.168.1.10              | [OK] Normal    |
| 5     | Multiple failed attempts from 10.0.0.99       | [!] SUSPICIOUS |
| 6     | Unauthorized device detected on SSID: LabWiFi | [!] SUSPICIOUS |
| 7     | Deauthentication flood detected               | [!] SUSPICIOUS |
| 8     | Normal traffic from 192.168.1.15              | [OK] Normal    |

- Total: 8 | Suspicious: 5 | Normal: 3
- Thread output order varies on each run (proves parallel execution)

---

## Results
Wireless attacks were successfully detected using multicore programming in Python. 8 threads were launched simultaneously, each analyzing one log entry. 5 suspicious activities were detected including failed logins, unknown MAC, unauthorized device, and deauthentication flood. 3 entries were normal. The varying thread output order confirms true parallel execution across multiple CPU cores.
