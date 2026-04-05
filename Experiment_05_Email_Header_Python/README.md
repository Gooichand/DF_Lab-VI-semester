# Experiment 5 - Email Header Analysis using Python

## What This Does
Analyzes raw email headers to extract forensic information including sender details, IP addresses, mail server routing hops, and authentication results. Used to detect phishing and spoofed emails.

## How It Works
- Parses the email header using regular expressions
- Extracts: From, To, Subject, Date, Message-ID
- Finds all IP addresses embedded in the header
- Lists all mail server hops from Received fields
- Checks Authentication-Results for SPF, DKIM, DMARC failures
- Warns if authentication failures are found (indicates spoofed email)

## How to Run
```powershell
python email_header.py
```
When prompted, just press ENTER to use the built-in sample header.
Or paste your own email header and type `END` on a new line to finish.

## Expected Output
- From, To, Subject, Date, Message-ID fields
- 3 IP addresses found
- 2 mail server hops listed
- SPF/DKIM/DMARC failure warning displayed

## Key Concepts
- Email Header — technical routing information attached to every email
- Received fields — each mail server adds one; shows the email's travel path
- SPF — checks if sender IP is authorized to send for that domain
- DKIM — digital signature to verify email was not tampered
- DMARC — policy that combines SPF and DKIM results
- X-Originating-IP — often reveals the real sender's IP address
