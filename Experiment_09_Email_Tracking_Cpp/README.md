# Experiment 9 - Tracking Emails and Investigating Email Crimes

---

## Aim / Objective
To design and implement a Python program to analyze email headers, extract sender IP addresses and mail server routing paths, and detect authentication failures in order to investigate email-based cyber crimes such as phishing, spam, and identity theft.

---

## Theory / Background
Email crimes include phishing, spam, fraud, and identity theft. Every email has two parts: the body (visible content) and the header (technical routing information). The `From` field in an email can be easily forged by attackers, but the `Received` fields added by each mail server reveal the true routing path and originating IP address. The `X-Originating-IP` header often directly reveals the sender's real IP. SPF, DKIM, and DMARC are email authentication protocols — their failure indicates the email was not sent from an authorized server, confirming spoofing. Python's `re` (regex) module efficiently extracts IP addresses using the pattern `\b(\d{1,3}\.){3}\d{1,3}\b`. Tracing the IP address allows investigators to identify the geographic location and ISP of the attacker.

---

## Main Code

```python
import re

SAMPLE = """\
From: hacker@phishing.com
To: victim@gmail.com
Subject: Your account is compromised!
Date: Mon, 3 Mar 2026 10:00:00 +0530
Message-ID: <xyz789@fake.com>
Received: from mail.fake.com (192.168.0.15) by mx.gmail.com
Received: from unknown (10.0.0.99) by mail.fake.com
X-Originating-IP: 203.0.113.45
Authentication-Results: spf=fail dkim=fail dmarc=fail
"""

data = SAMPLE

ips = list(dict.fromkeys(re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', data)))
print("Extracted IP Addresses:")
for ip in ips:
    print(f"  -> {ip}")

hops = re.findall(r'^Received:.*', data, re.MULTILINE)
for i, h in enumerate(hops, 1):
    print(f"Hop {i}: {h.strip()}")

for label, pat in [("From", r'^From:\s*(.+)'), ("To", r'^To:\s*(.+)'),
                   ("Subject", r'^Subject:\s*(.+)'), ("Date", r'^Date:\s*(.+)')]:
    m = re.search(pat, data, re.MULTILINE)
    if m: print(f"{label}: {m.group(1).strip()}")

auth = re.search(r'Authentication-Results:\s*(.+)', data)
if auth and 'fail' in auth.group(1).lower():
    print("[!] WARNING: SPF/DKIM/DMARC failures - possible spoofed/phishing email!")
```

**Run:** `python email_track.py` — Press ENTER at prompt to use built-in sample.

---

## Observations & Data

| Field      | Value                          |
|------------|--------------------------------|
| From       | hacker@phishing.com            |
| To         | victim@gmail.com               |
| Subject    | Your account is compromised!   |
| Date       | Mon, 3 Mar 2026 10:00:00 +0530 |
| Message-ID | xyz789@fake.com                |

| Hop | Routing Path                                       |
|-----|----------------------------------------------------|
| 1   | from mail.fake.com (192.168.0.15) by mx.gmail.com |
| 2   | from unknown (10.0.0.99) by mail.fake.com         |

- IPs Extracted: 192.168.0.15, 10.0.0.99, 203.0.113.45
- Auth: spf=fail, dkim=fail, dmarc=fail → WARNING issued

---

## Results
Email sender IP was successfully tracked using Python. 3 IP addresses were extracted from the header including the originating IP 203.0.113.45. 2 mail server hops were traced showing the complete email routing path. SPF, DKIM, and DMARC authentication all failed, confirming the email is a spoofed phishing attempt. The program demonstrates that Python-based email header analysis is an effective forensic technique for investigating email crimes.
