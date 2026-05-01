# Experiment 1 - Spoofing Detection using Multicore Programming

---

## Aim / Objective
To implement a multithreaded Python program using multicore processing to simulate spoofing detection by analyzing network packets in parallel, where each thread independently checks a packet for suspicious TTL values indicating IP spoofing.

---

## Theory / Background
Multicore programming allows multiple tasks to run simultaneously on different CPU cores, improving speed and efficiency. In network forensics, large volumes of packets must be analyzed quickly to detect spoofing attacks. A spoofed packet has a forged source IP address to hide the attacker's identity. TTL (Time To Live) is a field in the IP header that decreases at each hop; abnormally low TTL values (below 10) indicate a spoofed or manipulated packet. Python's `threading` module enables parallel execution where each thread handles one packet independently. A `Lock` object ensures that only one thread prints to the console at a time, preventing garbled output.

---

## Main Code

```python
import threading, time, sys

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

threads = [threading.Thread(target=analyzePacket, args=(p,)) for p in PACKETS]
for t in threads: t.start()
for t in threads: t.join()
print("All packets analyzed successfully.")
```

**Run:** `python spoof.py`

---

## Observations & Data

| Packet | Source IP     | TTL | Status          |
|--------|--------------|-----|-----------------|
| 1      | 192.168.1.10 | 64  | Normal          |
| 2      | 10.0.0.100   | 6   | *** SPOOFED *** |
| 3      | 172.16.5.45  | 4   | *** SPOOFED *** |
| 4      | 192.168.1.20 | 128 | Normal          |
| 5      | 203.0.113.99 | 3   | *** SPOOFED *** |

- Thread IDs are different for every packet (proves parallel execution)
- Output order varies on each run (threads run simultaneously)
- Packets with TTL < 10 are flagged as SPOOFED

---

## Results
The multithreaded spoofing detection program was successfully executed. 5 threads were launched in parallel, each analyzing one packet. 3 packets were detected as SPOOFED (TTL: 6, 4, 3) and 2 packets were Normal (TTL: 64, 128). The program demonstrated that multicore programming improves packet analysis speed and efficiency in digital forensics.
