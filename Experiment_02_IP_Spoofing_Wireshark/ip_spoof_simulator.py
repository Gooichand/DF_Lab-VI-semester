"""
Experiment 2 - IP Spoofing Detection Simulator
Simulates Wireshark-style packet capture and analysis without needing a live network.
"""
import random
import time

PACKETS = [
    {"no": 1,  "src": "192.168.1.5",  "dst": "10.0.0.1",    "ttl": 64,  "checksum": "valid"},
    {"no": 2,  "src": "10.0.0.100",   "dst": "192.168.1.5",  "ttl": 6,   "checksum": "invalid"},
    {"no": 3,  "src": "172.16.5.45",  "dst": "192.168.0.10", "ttl": 4,   "checksum": "invalid"},
    {"no": 4,  "src": "192.168.1.20", "dst": "10.0.0.2",     "ttl": 128, "checksum": "valid"},
    {"no": 5,  "src": "203.0.113.99", "dst": "192.168.1.1",  "ttl": 3,   "checksum": "invalid"},
    {"no": 6,  "src": "192.168.1.30", "dst": "8.8.8.8",      "ttl": 64,  "checksum": "valid"},
    {"no": 7,  "src": "10.10.10.10",  "dst": "192.168.1.10", "ttl": 2,   "checksum": "invalid"},
]

LOCAL_RANGE = "192.168."

def is_spoofed(pkt):
    reasons = []
    if pkt["ttl"] < 10:
        reasons.append(f"TTL={pkt['ttl']} (abnormally low)")
    if pkt["checksum"] == "invalid":
        reasons.append("Checksum invalid")
    if not pkt["src"].startswith(LOCAL_RANGE):
        reasons.append(f"Src IP outside local range")
    return reasons

def run():
    print("=" * 65)
    print("  IP Spoofing Detection Simulator  (Wireshark-style Analysis)")
    print("=" * 65)
    print(f"\n{'No':<5} {'Source IP':<18} {'Dest IP':<18} {'TTL':<6} {'Checksum':<10} Status")
    print("-" * 65)

    spoofed_count = 0
    for pkt in PACKETS:
        time.sleep(0.3)
        reasons = is_spoofed(pkt)
        if reasons:
            status = "*** SPOOFED ***"
            spoofed_count += 1
        else:
            status = "Normal"
        print(f"{pkt['no']:<5} {pkt['src']:<18} {pkt['dst']:<18} {pkt['ttl']:<6} {pkt['checksum']:<10} {status}")
        if reasons:
            for r in reasons:
                print(f"      >> Reason: {r}")

    print("\n" + "=" * 65)
    print(f"  Total Packets Analyzed : {len(PACKETS)}")
    print(f"  Spoofed Packets Detected: {spoofed_count}")
    print(f"  Normal Packets          : {len(PACKETS) - spoofed_count}")
    print("=" * 65)
    print("\nIP Spoofing Analysis Completed Successfully.")

if __name__ == "__main__":
    run()
