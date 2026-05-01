# How It Works - Experiment 7 (Wireless Attack Investigation using Multicore Programming)

---

## Target of This Experiment
To demonstrate how multicore/multithreaded programming can be applied to wireless forensics by analyzing multiple wireless log entries simultaneously in parallel threads, detecting suspicious activities faster than sequential single-threaded analysis.

---

## How This Experiment Works
1. A list of 8 wireless log entries is defined, each representing a different network event.
2. The program creates one thread per log entry using `threading.Thread`, naming each thread by its log ID.
3. All 8 threads are started simultaneously using `t.start()` — they run in parallel.
4. Each thread calls `analyze_log()` which:
   - Waits 0.2 seconds (simulates processing time)
   - Converts the log entry to lowercase
   - Checks if any suspicious keyword is present: `failed`, `unknown`, `unauthorized`, `flood`, `multiple`
   - Prints `[!] SUSPICIOUS` with the entry text, or `[OK] Normal`
5. A `threading.Lock()` ensures only one thread writes to the console at a time.
6. The main thread waits for all threads to finish using `t.join()`.
7. A final summary shows total, suspicious, and normal counts.

---

## Input and Output

**Input:**
- No user input required.
- Log entries are hardcoded in the LOGS list inside the program.

**Output:**
```
============================================================
  Wireless Attack Investigator -- Multicore Analysis
============================================================

Launching 8 threads for parallel log analysis...

  [Thread-1] Log #1: [OK] Normal
  [Thread-3] Log #3: [!] SUSPICIOUS
       Entry: Unknown MAC detected: FF:FF:FF:FF:FF:FF
  [Thread-2] Log #2: [!] SUSPICIOUS
       Entry: Failed login attempt from 192.168.1.50
  [Thread-5] Log #5: [!] SUSPICIOUS
       Entry: Multiple failed attempts from 10.0.0.99
  [Thread-4] Log #4: [OK] Normal
  [Thread-6] Log #6: [!] SUSPICIOUS
       Entry: Unauthorized device detected on SSID: LabWiFi
  [Thread-7] Log #7: [!] SUSPICIOUS
       Entry: Deauthentication flood detected
  [Thread-8] Log #8: [OK] Normal

============================================================
  Total Logs Analyzed  : 8
  Suspicious Activities: 5
  Normal Activities    : 3
============================================================
Wireless Investigation Completed Successfully.
```
Note: Thread output order changes on every run — this proves parallel execution.

---

## Tools Used
| Tool / Library      | Purpose                                          |
|---------------------|--------------------------------------------------|
| Python 3.x          | Programming language                             |
| `threading` module  | Create and manage parallel threads               |
| `threading.Lock`    | Prevent garbled output from concurrent threads   |
| `time` module       | Simulate processing delay per log entry          |
| Terminal / PowerShell | Run the Python script                          |

---

## 5 Questions and Answers

**Q1. What is a deauthentication flood attack on a wireless network?**
A1. A deauthentication flood attack is a type of DoS (Denial of Service) attack where the attacker sends a large number of fake deauthentication frames to force all connected devices to disconnect from the Wi-Fi access point. This can be used to disrupt network service or force devices to reconnect to a rogue access point.

**Q2. What is MAC address spoofing?**
A2. MAC address spoofing is when an attacker changes their device's hardware MAC address to impersonate another device or bypass MAC-based access controls. In wireless forensics, an unknown or broadcast MAC address (FF:FF:FF:FF:FF:FF) is a strong indicator of MAC spoofing.

**Q3. How does multithreading improve wireless log analysis performance?**
A3. Without multithreading, logs are analyzed one by one sequentially. With multithreading, all log entries are analyzed simultaneously in parallel threads. For 8 logs each taking 0.2 seconds, sequential analysis takes 1.6 seconds while parallel analysis takes only ~0.2 seconds — an 8x speedup.

**Q4. What keywords are used to detect suspicious wireless activity in this experiment?**
A4. The keywords used are: `failed` (failed login/brute force), `unknown` (unknown MAC address/device), `unauthorized` (unauthorized device or access), `flood` (deauthentication or packet flood attack), and `multiple` (multiple repeated attempts indicating automated attack).

**Q5. What is a rogue access point and how is it detected?**
A5. A rogue access point is an unauthorized Wi-Fi access point set up by an attacker to intercept network traffic (man-in-the-middle attack). It is detected in wireless logs by looking for unauthorized device entries, unknown SSIDs, or devices connecting to unexpected access points.
