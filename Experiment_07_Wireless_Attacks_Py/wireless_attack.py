# -*- coding: utf-8 -*-
"""
Experiment 7 - Wireless Attack Investigation using Multicore (Threading)
Analyzes wireless log entries in parallel threads.
No external libraries required.
"""
import threading, time, sys

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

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
lock    = threading.Lock()
results = []

def analyze_log(log):
    time.sleep(0.2)
    lower      = log["entry"].lower()
    suspicious = any(kw in lower for kw in KEYWORDS)
    with lock:
        status = "[!] SUSPICIOUS" if suspicious else "[OK] Normal"
        print(f"  [Thread-{threading.current_thread().name}] Log #{log['id']}: {status}")
        if suspicious:
            print(f"       Entry: {log['entry']}")
        results.append((log["id"], suspicious))

def run():
    print("=" * 60)
    print("  Wireless Attack Investigator -- Multicore Analysis")
    print("=" * 60)
    print(f"\nLaunching {len(LOGS)} threads for parallel log analysis...\n")

    threads = [threading.Thread(target=analyze_log, args=(log,), name=str(log["id"])) for log in LOGS]
    for t in threads: t.start()
    for t in threads: t.join()

    sus_count = sum(1 for _, s in results if s)
    print("\n" + "=" * 60)
    print(f"  Total Logs Analyzed  : {len(results)}")
    print(f"  Suspicious Activities: {sus_count}")
    print(f"  Normal Activities    : {len(results) - sus_count}")
    print("=" * 60)
    print("\nWireless Investigation Completed Successfully.")

if __name__ == "__main__":
    run()
