# -*- coding: utf-8 -*-
"""
Experiment 5 - Email Header Analyzer
Extracts forensic information from raw email headers.
No external libraries required.
Run: python email_header.py
     Press ENTER at the prompt to use the built-in sample header.
"""
import re, sys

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

def analyze(header):
    print("\n--- Email Header Forensic Analysis ---\n")
    for label, pattern in [
        ("From",    r"^From:\s*(.+)"),
        ("To",      r"^To:\s*(.+)"),
        ("Subject", r"^Subject:\s*(.+)"),
        ("Date",    r"^Date:\s*(.+)"),
        ("Msg-ID",  r"^Message-ID:\s*(.+)"),
    ]:
        m = re.search(pattern, header, re.MULTILINE)
        print(f"  {label:<10}: {m.group(1).strip() if m else 'Not found'}")

    ips = list(dict.fromkeys(re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', header)))
    print(f"\n  IP Addresses Found ({len(ips)}):")
    for ip in ips:
        print(f"    -> {ip}")

    received = re.findall(r"^Received:.*", header, re.MULTILINE)
    print(f"\n  Mail Server Hops ({len(received)}):")
    for i, hop in enumerate(received, 1):
        print(f"    Hop {i}: {hop.strip()}")

    auth = re.search(r"Authentication-Results:\s*(.+)", header)
    if auth:
        print(f"\n  Auth Results: {auth.group(1).strip()}")
        if "fail" in auth.group(1).lower():
            print("  [!] WARNING: SPF/DKIM/DMARC failures - possible spoofed email!")

    print("\n  Analysis Completed Successfully.")

def main():
    print("=== Email Header Analyzer ===")

    # Non-interactive mode (piped input or no TTY) - use sample directly
    if not sys.stdin.isatty():
        print("(Non-interactive mode - using built-in sample header)\n")
        analyze(SAMPLE_HEADER)
        return

    print("Press ENTER to use built-in sample, or paste header (type END to finish):\n")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line == "END":
            break
        if line == "" and not lines:
            analyze(SAMPLE_HEADER)
            return
        lines.append(line)

    analyze("\n".join(lines) if lines else SAMPLE_HEADER)

if __name__ == "__main__":
    main()
