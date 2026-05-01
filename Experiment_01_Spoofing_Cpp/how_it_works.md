# How It Works - Experiment 1 (Spoofing Detection using Multicore Programming)

---

## Target of This Experiment
To demonstrate how multicore/multithreaded programming can be used to speed up network packet analysis for detecting IP spoofing attacks in digital forensics investigations.

---

## How This Experiment Works
1. A list of 5 simulated network packets is defined, each with a Source IP, Destination IP, and TTL value.
2. The program creates one thread per packet using `threading.Thread`.
3. All 5 threads are started simultaneously — they run in parallel on multiple CPU cores.
4. Each thread calls `analyzePacket()` which checks if the packet's TTL is less than 10.
5. If TTL < 10, the packet is flagged as `*** SPOOFED ***`; otherwise it is marked `Normal`.
6. A `threading.Lock()` ensures only one thread writes to the console at a time (no garbled output).
7. The main thread waits for all threads to finish using `t.join()`.
8. A final summary message is printed after all threads complete.

---

## Input and Output

**Input:**
- No user input required.
- Packet data is hardcoded inside the program (5 packets with different TTL values).

**Output:**
```
=================================================================
  Spoofing Detection - Multicore Programming
=================================================================

Launching 5 threads...

Thread 22496 is analyzing packet 1 | Src: 192.168.1.10 | TTL: 64  | Status: Normal
Thread 10220 is analyzing packet 2 | Src: 10.0.0.100   | TTL: 6   | Status: *** SPOOFED ***
Thread 23236 is analyzing packet 3 | Src: 172.16.5.45  | TTL: 4   | Status: *** SPOOFED ***
Thread 24500 is analyzing packet 4 | Src: 192.168.1.20 | TTL: 128 | Status: Normal
Thread 10516 is analyzing packet 5 | Src: 203.0.113.99 | TTL: 3   | Status: *** SPOOFED ***

All packets analyzed successfully.
```
Note: Thread IDs and output order change on every run.

---

## Tools Used
| Tool / Library     | Purpose                                      |
|--------------------|----------------------------------------------|
| Python 3.x         | Programming language                         |
| `threading` module | Create and manage parallel threads           |
| `threading.Lock`   | Prevent garbled output from concurrent threads|
| `time` module      | Simulate processing delay per packet         |
| Terminal / PowerShell | Run the Python script                     |

---

## 5 Questions and Answers

**Q1. What is IP spoofing?**
A1. IP spoofing is a technique where an attacker sends network packets with a forged (fake) source IP address to hide their real identity and make tracing difficult.

**Q2. Why is TTL used to detect spoofed packets?**
A2. TTL (Time To Live) decreases by 1 at each router hop. Spoofed packets often have abnormally low TTL values (below 10) because they are crafted close to the destination or manipulated, making TTL a reliable spoofing indicator.

**Q3. What is the role of threading.Lock() in this program?**
A3. `threading.Lock()` ensures that only one thread can write to the console at a time. Without it, multiple threads printing simultaneously would produce garbled, mixed-up output.

**Q4. How does multicore programming improve forensic analysis?**
A4. Multicore programming allows multiple packets to be analyzed simultaneously on different CPU cores, reducing total analysis time significantly compared to single-threaded sequential processing.

**Q5. Why does the output order change on every run?**
A5. Because all threads start at nearly the same time and the OS scheduler decides which thread gets CPU time first. This non-deterministic order proves that threads are truly running in parallel.
