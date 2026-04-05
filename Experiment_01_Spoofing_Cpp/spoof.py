# -*- coding: utf-8 -*-
"""
Experiment 1 - Implementation of Spoofing Assignment using Multicore Programming
Simulates multithreaded packet analysis for spoofing detection.
Run: python spoof.py
"""
import threading
import time
import sys

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

PACKETS = [
    {"id": 1, "src": "192.168.1.10", "dst": "10.0.0.1",     "ttl": 64},
    {"id": 2, "src": "10.0.0.100",   "dst": "192.168.1.5",  "ttl": 6},
    {"id": 3, "src": "172.16.5.45",  "dst": "192.168.0.10", "ttl": 4},
    {"id": 4, "src": "192.168.1.20", "dst": "10.0.0.2",     "ttl": 128},
    {"id": 5, "src": "203.0.113.99", "dst": "192.168.1.1",  "ttl": 3},
]

lock = threading.Lock()

def analyzePacket(pkt):
    time.sleep(0.1)
    suspicious = pkt["ttl"] < 10
    with lock:
        print(
            f"Thread {threading.current_thread().ident} "
            f"is analyzing packet {pkt['id']} | "
            f"Src: {pkt['src']} | TTL: {pkt['ttl']} | "
            f"Status: {'*** SPOOFED ***' if suspicious else 'Normal'}"
        )

def main():
    print("=" * 65)
    print("  Spoofing Detection - Multicore Programming")
    print("=" * 65)
    print(f"\nLaunching {len(PACKETS)} threads...\n")

    threads = [threading.Thread(target=analyzePacket, args=(p,)) for p in PACKETS]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print("\nAll packets analyzed successfully.")
    print("=" * 65)

if __name__ == "__main__":
    main()
