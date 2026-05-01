# How It Works - Experiment 9 (Tracking Emails and Investigating Email Crimes)

---

## Target of This Experiment
To trace the origin of a criminal email by extracting all IP addresses, mail server routing hops, and authentication failure indicators from the raw email header — helping investigators identify the attacker's real IP address and confirm email spoofing.

---

## How This Experiment Works
1. A sample phishing email header is stored as a multi-line string in the program.
2. `re.findall()` with the IP regex `\b(?:\d{1,3}\.){3}\d{1,3}\b` extracts all IP addresses from the entire header text.
3. `dict.fromkeys()` removes duplicate IPs while preserving order.
4. `re.findall()` with `^Received:.*` extracts all Received fields (mail server hops) in order from top to bottom.
5. Individual fields (From, To, Subject, Date) are extracted using `re.search()` with field-specific patterns.
6. The Authentication-Results field is checked for the word "fail" — if found, a WARNING is printed.
7. In interactive mode, pressing ENTER uses the built-in sample; pasting a header and typing END analyzes custom input.
8. `sys.stdin.isatty()` detects non-interactive mode (piped input) and automatically uses the sample.

---

## Input and Output

**Input Option 1:** Press ENTER → uses built-in phishing email header sample.
**Input Option 2:** Paste any raw email header, then type `END` on a new line.

**Output:**
```
=== Email Crime Investigator ===
Paste email header (type END to finish), or press ENTER for sample:

(Using built-in sample header)

Extracted IP Addresses:
  -> 192.168.0.15
  -> 10.0.0.99
  -> 203.0.113.45

Mail Server Hops:
  Hop 1: Received: from mail.fake.com (192.168.0.15) by mx.gmail.com
  Hop 2: Received: from unknown (10.0.0.99) by mail.fake.com
  From: hacker@phishing.com
  To: victim@gmail.com
  Subject: Your account is compromised!
  Date: Mon, 3 Mar 2026 10:00:00 +0530

  [!] WARNING: SPF/DKIM/DMARC failures - possible spoofed/phishing email!

Email Investigation Completed Successfully.
```

---

## Tools Used
| Tool / Library   | Purpose                                              |
|------------------|------------------------------------------------------|
| Python 3.x       | Programming language                                 |
| `re` module      | Regular expressions to extract IPs and header fields |
| `sys` module     | Detect interactive vs non-interactive stdin          |
| Terminal / PowerShell | Run the Python script                           |
| MXToolbox (online) | Real tool for online email header analysis        |
| Gmail / Outlook  | Source of real email headers for testing             |

---

## 5 Questions and Answers

**Q1. What types of email crimes can be investigated using header analysis?**
A1. Email header analysis can help investigate phishing attacks (fake login pages), spam campaigns, email fraud (fake invoices or wire transfer requests), identity theft (impersonating someone), and business email compromise (BEC) where attackers impersonate executives to authorize fraudulent transactions.

**Q2. How do the Received fields help trace the email's origin?**
A2. Each mail server that handles the email adds a "Received" field with its own IP address and the IP of the server it received the email from. Reading these fields from bottom to top traces the email's complete journey from the original sender to the final recipient's mail server.

**Q3. What is the difference between Experiment 5 and Experiment 9?**
A3. Both experiments analyze email headers using Python regex. Experiment 5 focuses on the analysis format (extracting fields, IPs, hops, auth results) for forensic reporting. Experiment 9 focuses on the investigation/crime tracking angle — tracing the criminal's IP, identifying the routing path, and confirming spoofing through auth failures.

**Q4. What is X-Originating-IP and why is it important in email crime investigation?**
A4. X-Originating-IP is a non-standard email header field added by some mail servers (like Yahoo and older Gmail) that directly records the IP address of the device that originally composed and sent the email. This IP can be used to identify the attacker's ISP, geographic location, and potentially their identity.

**Q5. Can email headers be completely faked by an attacker?**
A5. Attackers can forge the "From", "Reply-To", and some other fields. However, the "Received" fields added by legitimate mail servers (like Gmail's mx.gmail.com) cannot be forged because they are added by the receiving server, not the sender. The last "Received" field (at the bottom) is the most trustworthy as it was added by the first server that received the email from the attacker.
