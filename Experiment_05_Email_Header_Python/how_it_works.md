# How It Works - Experiment 5 (Email Header Analysis using Python)

---

## Target of This Experiment
To automatically extract forensic information from raw email headers using Python regex, identify the real sender IP address, trace the mail server routing path, and detect authentication failures that indicate phishing or spoofed emails.

---

## How This Experiment Works
1. A sample phishing email header is stored as a multi-line string in the program.
2. The program uses `re.search()` with regex patterns to extract From, To, Subject, Date, and Message-ID fields.
3. `re.findall()` with the IP regex pattern `\b(?:\d{1,3}\.){3}\d{1,3}\b` extracts all IP addresses from the entire header.
4. `re.findall()` with `^Received:.*` extracts all Received fields (mail server hops) in order.
5. The Authentication-Results field is checked for the word "fail" — if found, a WARNING is printed.
6. In interactive mode, the user can press ENTER to use the built-in sample, or paste their own email header and type END to finish.
7. The program handles non-interactive stdin (piped input) gracefully using `sys.stdin.isatty()`.

---

## Input and Output

**Input Option 1:** Press ENTER at the prompt → uses built-in sample header automatically.
**Input Option 2:** Paste any raw email header line by line, then type `END` and press Enter.

**Output:**
```
=== Email Header Analyzer ===
Press ENTER to use built-in sample, or paste header (type END to finish):

--- Email Header Forensic Analysis ---

  From      : attacker@phishing-site.com
  To        : victim@gmail.com
  Subject   : Urgent: Verify Your Account Now
  Date      : Mon, 3 Mar 2026 10:00:00 +0530
  Msg-ID    : <abc123@mail.fake.com>

  IP Addresses Found (3):
    -> 192.168.0.15
    -> 10.0.0.99
    -> 203.0.113.45

  Mail Server Hops (2):
    Hop 1: Received: from mail.fake.com (192.168.0.15) by mx.gmail.com
    Hop 2: Received: from unknown (10.0.0.99) by mail.fake.com

  Auth Results: spf=fail; dkim=fail; dmarc=fail
  [!] WARNING: SPF/DKIM/DMARC failures - possible spoofed email!

  Analysis Completed Successfully.
```

---

## Tools Used
| Tool / Library   | Purpose                                              |
|------------------|------------------------------------------------------|
| Python 3.x       | Programming language                                 |
| `re` module      | Regular expressions to extract fields and IPs        |
| `sys` module     | Detect interactive vs non-interactive stdin mode     |
| Terminal / PowerShell | Run the Python script                           |
| Gmail / Outlook  | Source of real email headers for testing             |

---

## 5 Questions and Answers

**Q1. What is an email header and what information does it contain?**
A1. An email header is a section of technical metadata attached to every email. It contains routing information including From, To, Subject, Date, Message-ID, Received fields (mail server hops), originating IP address, and authentication results (SPF, DKIM, DMARC).

**Q2. Why can't we trust the "From" field in an email header?**
A2. The "From" field can be easily forged by attackers using email spoofing tools. The real sender information is found in the "Received" fields and "X-Originating-IP" header, which are added by mail servers and are much harder to fake.

**Q3. What do SPF, DKIM, and DMARC stand for and what do they check?**
A3. SPF (Sender Policy Framework) checks if the sending IP is authorized to send email for that domain. DKIM (DomainKeys Identified Mail) verifies the email's digital signature to ensure it was not tampered. DMARC (Domain-based Message Authentication, Reporting and Conformance) combines SPF and DKIM to enforce domain email policies.

**Q4. How do you get the raw email header from Gmail or Outlook?**
A4. In Gmail: Open the email → click the three-dot menu → "Show original" → copy the header text. In Outlook: Open the email → File → Properties → Internet headers section. The raw header can then be pasted into this program.

**Q5. What is the significance of the X-Originating-IP header field?**
A5. X-Originating-IP is a non-standard header field added by some mail servers that directly reveals the IP address of the device that originally sent the email. This is extremely valuable in forensic investigations as it can be used to trace the attacker's location and ISP.
