# -*- coding: utf-8 -*-
"""
Experiment 3 - Web Spoofing Detection and Analysis
Simulates SSL certificate check + WHOIS domain age analysis.
Run: python web_spoof_detect.py
"""
import sys
from datetime import datetime

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

SITES = [
    {
        "url":            "https://www.google.com",
        "issuer":         "Google Trust Services LLC",
        "valid_to":       "2027-01-01",
        "domain_age_days": 9000,
        "browser_warning": False,
    },
    {
        "url":            "http://fakebank-login.com",
        "issuer":         "Unknown",
        "valid_to":       "2024-06-03",
        "domain_age_days": 2,
        "browser_warning": True,
    },
    {
        "url":            "https://secure-paypal-login.net",
        "issuer":         "Untrusted Authority",
        "valid_to":       "2024-06-11",
        "domain_age_days": 1,
        "browser_warning": True,
    },
    {
        "url":            "https://www.github.com",
        "issuer":         "DigiCert Inc",
        "valid_to":       "2027-03-01",
        "domain_age_days": 6500,
        "browser_warning": False,
    },
]

TRUSTED = {"Google Trust Services LLC", "DigiCert Inc", "Let's Encrypt", "Comodo CA"}

def analyze(site):
    issues = []
    if datetime.strptime(site["valid_to"], "%Y-%m-%d") < datetime.today():
        issues.append("SSL Certificate EXPIRED")
    if site["issuer"] not in TRUSTED:
        issues.append(f"Untrusted Issuer: {site['issuer']}")
    if site["domain_age_days"] < 30:
        issues.append(f"Domain Age: {site['domain_age_days']} day(s) - Newly registered")
    if site["browser_warning"]:
        issues.append("Browser Security Warning active")
    if not site["url"].startswith("https"):
        issues.append("No HTTPS - Insecure connection")
    return issues

def run():
    print("=" * 60)
    print("   Web Spoofing Detection Analyzer")
    print("=" * 60)

    for site in SITES:
        print(f"\nURL        : {site['url']}")
        print(f"Issuer     : {site['issuer']}")
        print(f"Valid To   : {site['valid_to']}")
        print(f"Domain Age : {site['domain_age_days']} days")
        issues = analyze(site)
        if issues:
            print("Status     : *** SPOOFED / SUSPICIOUS WEBSITE ***")
            for i in issues:
                print(f"  [!] {i}")
        else:
            print("Status     : Legitimate Website [OK]")
        print("-" * 60)

    print("\nWeb Spoofing Analysis Completed Successfully.")

if __name__ == "__main__":
    run()
