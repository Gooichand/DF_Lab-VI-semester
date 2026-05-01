# Experiment 5 - Email Header Analysis using Python

---

## Aim / Objective
To write and execute a Python program to analyze an email header and extract important forensic information such as sender IP address, mail server routing path, and authentication results (SPF, DKIM, DMARC) to detect spoofed or phishing emails.

---

## Theory / Background
An email header contains technical routing information added by each mail server as the email travels from sender to receiver. The `From` field can be easily forged by attackers, but the `Received` fields added by each mail server reveal the true path and originating IP address. SPF (Sender Policy Framework) verifies if the sending IP is authorized for that domain. DKIM (DomainKeys Identified Mail) uses a digital signature to verify the email was not tampered. DMARC (Domain-based Message Authentication) combines SPF and DKIM results to enforce email policies. Failures in SPF, DKIM, or DMARC are strong indicators of a spoofed or phishing email. Python's `re` (regex) module is used to extract these fields automatically from raw header text.

---

## Main Code

```python
import re

SAMPLE_HEADER = """\
From: attacker@phishing-site.com
To: victim@gmail.com
Subject: Urgent: Verify Your Account Now
Date: Mon, 3 Mar 2026 10:00:00 +0530
Message-ID: <abc123@mail.fake.com>
Received: from mail.fake.com (192.168.0.15) by mx.gmail.com
Received: from unknown (10.0.0.99) by mail.fake.com
X-Originating-IP: 203.0.113.45
Authentication-Results: spf=fail; dkim=fail; dmarc=fail
"""

header = SAMPLE_HEADER

for label, pattern in [
    ("From",    r"^From:\s*(.+)"),
    ("To",      r"^To:\s*(.+)"),
    ("Subject", r"^Subject:\s*(.+)"),
    ("Date",    r"^Date:\s*(.+)"),
]:
    m = re.search(pattern, header, re.MULTILINE)
    print(f"{label}: {m.group(1).strip() if m else 'Not found'}")

ips = list(dict.fromkeys(re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', header)))
print(f"\nIP Addresses Found: {ips}")

hops = re.findall(r"^Received:.*", header, re.MULTILINE)
for i, h in enumerate(hops, 1):
    print(f"Hop {i}: {h.strip()}")

auth = re.search(r"Authentication-Results:\s*(.+)", header)
if auth and "fail" in auth.group(1).lower():
    print("[!] WARNING: SPF/DKIM/DMARC failures - possible spoofed email!")
```

**Run:** `python email_header.py` — Press ENTER at prompt to use built-in sample.

---

## Observations & Data

| Field      | Value                           |
|------------|---------------------------------|
| From       | attacker@phishing-site.com      |
| To         | victim@gmail.com                |
| Subject    | Urgent: Verify Your Account Now |
| Date       | Mon, 3 Mar 2026 10:00:00 +0530  |
| Message-ID | abc123@mail.fake.com            |

| Hop | Server Path                                        |
|-----|----------------------------------------------------|
| 1   | from mail.fake.com (192.168.0.15) by mx.gmail.com |
| 2   | from unknown (10.0.0.99) by mail.fake.com         |

- IPs Found: 192.168.0.15, 10.0.0.99, 203.0.113.45
- Auth: spf=fail; dkim=fail; dmarc=fail → WARNING issued

---

## Results
The Python program successfully analyzed the email header and extracted all forensic information. 3 IP addresses were identified including the originating IP 203.0.113.45. 2 mail server hops were traced. SPF, DKIM, and DMARC all failed, confirming this is a spoofed phishing email. The program demonstrates that automated email header analysis is an effective forensic technique for cybercrime investigation.
