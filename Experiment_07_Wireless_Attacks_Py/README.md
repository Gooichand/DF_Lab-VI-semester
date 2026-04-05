# Experiment 7 - Wireless Attack Investigation using Multicore Programming

## What This Does
Analyzes wireless network log entries using multithreading (multicore programming) to detect suspicious wireless activities such as failed logins, unknown MAC addresses, unauthorized devices, and deauthentication flood attacks.

## How It Works
- 8 wireless log entries are defined
- Each log entry is assigned to its own thread
- All threads run simultaneously (parallel execution)
- Each thread checks its log entry for suspicious keywords:
  - `failed` — failed login attempt
  - `unknown` — unknown MAC address
  - `unauthorized` — unauthorized device
  - `flood` — deauthentication flood attack
  - `multiple` — multiple failed attempts
- Suspicious entries are flagged with `[!] SUSPICIOUS`
- Normal entries are marked `[OK] Normal`

## How to Run
```powershell
python wireless_attack.py
```

## Expected Output
- 8 threads launch simultaneously
- Thread output order varies (proves parallel execution)
- 5 suspicious entries detected
- 3 normal entries
- Summary printed at the end

## Key Concepts
- Multicore Programming — running multiple tasks simultaneously on different CPU cores
- threading.Thread — Python class for creating parallel threads
- Wireless Forensics — analyzing Wi-Fi logs to detect attacks
- Deauthentication Attack — attacker forces devices to disconnect from Wi-Fi
- MAC Address Spoofing — attacker uses a fake hardware address
