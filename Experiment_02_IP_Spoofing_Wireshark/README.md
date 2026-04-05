# Experiment 2 - IP Spoofing Detection and Analysis

## What This Does
Simulates Wireshark-style packet capture and analysis. Analyzes IP packet headers to detect spoofed packets based on TTL values, checksum validity, and source IP address range.

## How It Works
- A list of 7 simulated network packets is analyzed
- Each packet is checked for 3 spoofing indicators:
  1. TTL value below 10 (abnormally low)
  2. Invalid checksum
  3. Source IP outside local network range (192.168.x.x)
- Packets failing any check are flagged as SPOOFED with reasons listed

## How to Run
```powershell
python ip_spoof_simulator.py
```

## Expected Output
- Table showing all packets with Source IP, Dest IP, TTL, Checksum, Status
- SPOOFED packets show reasons below them
- Summary showing total analyzed, spoofed count, normal count

## Key Concepts
- TTL (Time To Live) — attackers often use very low TTL values
- Checksum — invalid checksum indicates tampered packet header
- Source IP — spoofed packets often come from outside the local subnet
- This simulates what Wireshark shows when you apply the `ip` filter
