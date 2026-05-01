# Experiment 2 - IP Spoofing Detection and Analysis

---

## Aim / Objective
To capture and analyze network packets in order to detect IP spoofing by examining packet header fields such as Source IP address, TTL (Time To Live), and checksum values using a Wireshark-style Python simulation.

---

## Theory / Background
IP spoofing is a technique where an attacker sends packets with a forged source IP address to hide their real identity. Every IP packet contains a header with fields like Source IP, Destination IP, TTL, and Header Checksum. Spoofed packets often have abnormally low TTL values (below 10), invalid checksums, and source IPs outside the local network range. TTL decreases by 1 at each router hop; a very low TTL means the packet was crafted close to the destination or manipulated. Checksum errors indicate the packet header was tampered with after creation. By checking these three indicators together, spoofed packets can be reliably identified from normal traffic.

---

## Main Code

```python
import time

PACKETS = [
    {"no": 1, "src": "192.168.1.5",  "dst": "10.0.0.1",    "ttl": 64,  "checksum": "valid"},
    {"no": 2, "src": "10.0.0.100",   "dst": "192.168.1.5",  "ttl": 6,   "checksum": "invalid"},
    {"no": 3, "src": "172.16.5.45",  "dst": "192.168.0.10", "ttl": 4,   "checksum": "invalid"},
    {"no": 4, "src": "192.168.1.20", "dst": "10.0.0.2",     "ttl": 128, "checksum": "valid"},
    {"no": 5, "src": "203.0.113.99", "dst": "192.168.1.1",  "ttl": 3,   "checksum": "invalid"},
    {"no": 6, "src": "192.168.1.30", "dst": "8.8.8.8",      "ttl": 64,  "checksum": "valid"},
    {"no": 7, "src": "10.10.10.10",  "dst": "192.168.1.10", "ttl": 2,   "checksum": "invalid"},
]

LOCAL_RANGE = "192.168."

def is_spoofed(pkt):
    reasons = []
    if pkt["ttl"] < 10:
        reasons.append(f"TTL={pkt['ttl']} (abnormally low)")
    if pkt["checksum"] == "invalid":
        reasons.append("Checksum invalid")
    if not pkt["src"].startswith(LOCAL_RANGE):
        reasons.append("Src IP outside local range")
    return reasons

for pkt in PACKETS:
    reasons = is_spoofed(pkt)
    status = "*** SPOOFED ***" if reasons else "Normal"
    print(f"{pkt['no']:<5} {pkt['src']:<18} {pkt['ttl']:<6} {pkt['checksum']:<10} {status}")
    for r in reasons:
        print(f"      >> Reason: {r}")
```

**Run:** `python ip_spoof_simulator.py`

---

## Observations & Data

| Pkt | Source IP     | TTL | Checksum | Status          |
|-----|--------------|-----|----------|-----------------|
| 1   | 192.168.1.5  | 64  | valid    | Normal          |
| 2   | 10.0.0.100   | 6   | invalid  | *** SPOOFED *** |
| 3   | 172.16.5.45  | 4   | invalid  | *** SPOOFED *** |
| 4   | 192.168.1.20 | 128 | valid    | Normal          |
| 5   | 203.0.113.99 | 3   | invalid  | *** SPOOFED *** |
| 6   | 192.168.1.30 | 64  | valid    | Normal          |
| 7   | 10.10.10.10  | 2   | invalid  | *** SPOOFED *** |

- Total Packets Analyzed: 7 | Spoofed: 4 | Normal: 3

---

## Results
IP spoofing was successfully detected by analyzing IP packet header fields. 4 out of 7 packets were identified as spoofed based on low TTL values, invalid checksums, and source IPs outside the local network range. Normal packets had valid TTL (64, 128), correct checksums, and local source IPs. The simulation accurately replicates Wireshark-style packet analysis.
