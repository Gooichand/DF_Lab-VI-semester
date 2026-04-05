# -*- coding: utf-8 -*-
"""
Experiment 9 - Tracking Emails and Investigating Email Crimes
Extracts IP addresses and forensic data from email headers.
Run: python email_track.py
     Press ENTER at the prompt to use the built-in sample.
"""
import re
import sys

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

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

def parse(data):
    print("\nExtracted IP Addresses:")
    ips = list(dict.fromkeys(re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', data)))
    for ip in ips:
        print(f"  -> {ip}")

    print("\nMail Server Hops:")
    hops = re.findall(r'^Received:.*', data, re.MULTILINE)
    for i, h in enumerate(hops, 1):
        print(f"  Hop {i}: {h.strip()}")

    for label, pat in [("From", r'^From:\s*(.+)'), ("To", r'^To:\s*(.+)'),
                       ("Subject", r'^Subject:\s*(.+)'), ("Date", r'^Date:\s*(.+)')]:
        m = re.search(pat, data, re.MULTILINE)
        if m:
            print(f"  {label}: {m.group(1).strip()}")

    auth = re.search(r'Authentication-Results:\s*(.+)', data)
    if auth and 'fail' in auth.group(1).lower():
        print("\n  [!] WARNING: SPF/DKIM/DMARC failures - possible spoofed/phishing email!")

    print("\nEmail Investigation Completed Successfully.")

def main():
    print("=== Email Crime Investigator ===")
    print("Paste email header (type END to finish), or press ENTER for sample:\n")

    if not sys.stdin.isatty():
        print("(Non-interactive mode - using built-in sample)\n")
        parse(SAMPLE)
        return

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line == "END":
            break
        if line == "" and not lines:
            print("(Using built-in sample header)\n")
            parse(SAMPLE)
            return
        lines.append(line)

    parse("\n".join(lines) if lines else SAMPLE)

if __name__ == "__main__":
    main()
