# Experiment 9 - Tracking Emails and Investigating Email Crimes

## What This Does
Investigates email-based cyber crimes by parsing email headers to extract sender IP addresses, mail server routing paths, and authentication failure indicators. Used to trace the origin of phishing, spam, and fraud emails.

## How It Works
- Parses a raw email header using regular expressions
- Extracts all IP addresses found anywhere in the header
- Lists all mail server hops from Received fields (shows email travel path)
- Extracts From, To, Subject, Date fields
- Detects SPF/DKIM/DMARC authentication failures
- Issues a warning if authentication failures are found

## How to Run
```powershell
python email_track.py
```
Press ENTER at the prompt to use the built-in sample header.
Or paste your own email header and type `END` on a new line to finish.

## Expected Output
- 3 IP addresses extracted: 192.168.0.15, 10.0.0.99, 203.0.113.45
- 2 mail server hops listed
- From/To/Subject/Date fields displayed
- SPF/DKIM/DMARC failure warning shown

## Key Concepts
- Email Header — contains the full routing history of an email
- Received Fields — each mail server stamps its IP when forwarding the email
- X-Originating-IP — header field that often reveals the real sender IP
- SPF/DKIM/DMARC — email authentication protocols; failures indicate spoofing
- Phishing — fraudulent emails designed to steal credentials or money
- Email Forensics — using header analysis to trace cybercriminals
