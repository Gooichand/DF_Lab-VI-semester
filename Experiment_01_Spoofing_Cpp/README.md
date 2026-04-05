# Experiment 1 - Spoofing Detection using Multicore Programming

## What This Does
Simulates multithreaded packet analysis to detect IP spoofing. Each packet is analyzed by a separate thread simultaneously, demonstrating multicore/parallel processing concepts used in real forensic tools.

## How It Works
- 5 packets are created with different Source IPs and TTL values
- Each packet is assigned to its own thread
- Threads run in parallel (multicore simulation)
- Packets with TTL < 10 are flagged as SPOOFED
- A mutex lock ensures thread-safe console output

## How to Run
```powershell
python spoof.py
```

## Expected Output
- Thread IDs printed for each packet
- Packets with low TTL marked as `*** SPOOFED ***`
- Normal packets marked as `Normal`
- "All packets analyzed successfully." at the end

## Key Concepts
- `threading.Thread` — creates parallel threads
- `threading.Lock` — prevents output overlap between threads
- TTL (Time To Live) — low TTL indicates possible spoofed packet
- Thread ID changes every run — proves parallel execution
