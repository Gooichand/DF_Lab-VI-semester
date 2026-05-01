# How It Works - Experiment 2 (IP Spoofing Detection and Analysis)

---

## Target of This Experiment
To simulate Wireshark-style IP packet analysis and automatically detect spoofed packets by checking TTL values, checksum validity, and source IP address range without needing a live network or Wireshark installed.

---

## How This Experiment Works
1. A list of 7 simulated network packets is defined with Source IP, Destination IP, TTL, and Checksum fields.
2. Each packet is passed to the `is_spoofed()` function which checks 3 conditions:
   - TTL < 10 (abnormally low — indicates spoofing)
   - Checksum == "invalid" (header was tampered)
   - Source IP does not start with "192.168." (outside local network)
3. If any condition is true, the packet is flagged as `*** SPOOFED ***` with reasons listed.
4. If all conditions pass, the packet is marked as `Normal`.
5. Results are printed in a formatted table with reasons shown below each spoofed packet.
6. A final summary shows total packets analyzed, spoofed count, and normal count.

---

## Input and Output

**Input:**
- No user input required.
- Packet data is hardcoded (7 packets with varying TTL, checksum, and IP values).

**Output:**
```
=================================================================
  IP Spoofing Detection Simulator  (Wireshark-style Analysis)
=================================================================

No    Source IP          Dest IP            TTL    Checksum   Status
-----------------------------------------------------------------
1     192.168.1.5        10.0.0.1           64     valid      Normal
2     10.0.0.100         192.168.1.5        6      invalid    *** SPOOFED ***
      >> Reason: TTL=6 (abnormally low)
      >> Reason: Checksum invalid
      >> Reason: Src IP outside local range
...
  Total Packets Analyzed : 7
  Spoofed Packets Detected: 4
  Normal Packets          : 3
```

---

## Tools Used
| Tool / Library   | Purpose                                        |
|------------------|------------------------------------------------|
| Python 3.x       | Programming language                           |
| `time` module    | Add delay between packet analysis (simulation) |
| Terminal / PowerShell | Run the Python script                    |
| Wireshark (optional) | Live packet capture and analysis          |
| Npcap (optional) | Packet capture driver for Wireshark on Windows |

---

## 5 Questions and Answers

**Q1. What is IP spoofing and why is it dangerous?**
A1. IP spoofing is forging the source IP address in a packet to hide the attacker's identity. It is dangerous because it enables DoS attacks, bypasses IP-based authentication, and makes tracing the attacker very difficult.

**Q2. What are the three indicators used to detect spoofed packets in this experiment?**
A2. The three indicators are: (1) TTL value below 10 (abnormally low), (2) Invalid header checksum (packet was tampered), and (3) Source IP outside the local network range (192.168.x.x).

**Q3. What is the role of TTL in IP spoofing detection?**
A3. TTL (Time To Live) starts at a value like 64 or 128 and decreases by 1 at each router. A very low TTL (below 10) suggests the packet was crafted artificially close to the destination or the TTL field was manually set to a low value by the attacker.

**Q4. What does an invalid checksum indicate?**
A4. An invalid checksum means the IP header data was modified after the packet was created. Since the checksum is calculated from the header fields, any change (like forging the source IP) will make the checksum incorrect.

**Q5. How does this simulation relate to real Wireshark analysis?**
A5. In real Wireshark analysis, you apply the `ip` filter, click on packets, and manually check the Internet Protocol header for TTL, checksum status, and source IP. This program automates that same process by checking the same fields programmatically.
