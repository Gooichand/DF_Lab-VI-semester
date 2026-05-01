# Experiment 3 - Web Spoofing Detection and Analysis

---

## Aim / Objective
To detect spoofed (fake/phishing) websites by analyzing SSL certificate validity, certificate issuer trust, domain registration age, browser security warnings, and HTTPS usage using a Python simulation.

---

## Theory / Background
Web spoofing (phishing) is an attack where fake websites are created to look like genuine ones to steal user credentials. SSL certificates are issued by trusted Certificate Authorities (CAs) like Google Trust Services, DigiCert, and Let's Encrypt to verify a website's identity. An expired or untrusted SSL certificate is a strong indicator of a fake website. Domain age is another key indicator — phishing sites are usually registered just days before an attack. Legitimate websites use HTTPS (encrypted connection) while fake sites often use plain HTTP. By combining SSL check, domain age, issuer trust, and browser warnings, spoofed websites can be reliably identified.

---

## Main Code

```python
from datetime import datetime

SITES = [
    {"url": "https://www.google.com",         "issuer": "Google Trust Services LLC",
     "valid_to": "2027-01-01", "domain_age_days": 9000, "browser_warning": False},
    {"url": "http://fakebank-login.com",       "issuer": "Unknown",
     "valid_to": "2024-06-03", "domain_age_days": 2,    "browser_warning": True},
    {"url": "https://secure-paypal-login.net", "issuer": "Untrusted Authority",
     "valid_to": "2024-06-11", "domain_age_days": 1,    "browser_warning": True},
    {"url": "https://www.github.com",          "issuer": "DigiCert Inc",
     "valid_to": "2027-03-01", "domain_age_days": 6500, "browser_warning": False},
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

for site in SITES:
    issues = analyze(site)
    print(f"URL: {site['url']}")
    if issues:
        print("Status: *** SPOOFED / SUSPICIOUS WEBSITE ***")
        for i in issues: print(f"  [!] {i}")
    else:
        print("Status: Legitimate Website [OK]")
```

**Run:** `python web_spoof_detect.py`

---

## Observations & Data

| Website                        | Issuer                    | Valid To   | Domain Age | Status      |
|-------------------------------|---------------------------|------------|------------|-------------|
| https://www.google.com        | Google Trust Services LLC | 2027-01-01 | 9000 days  | Legitimate  |
| http://fakebank-login.com     | Unknown                   | 2024-06-03 | 2 days     | SPOOFED     |
| https://secure-paypal-login.net | Untrusted Authority     | 2024-06-11 | 1 day      | SPOOFED     |
| https://www.github.com        | DigiCert Inc              | 2027-03-01 | 6500 days  | Legitimate  |

- fakebank-login.com: 5 issues (expired cert, untrusted issuer, new domain, browser warning, no HTTPS)
- secure-paypal-login.net: 4 issues detected

---

## Results
Web spoofing was successfully detected using SSL certificate verification and domain analysis. 2 out of 4 websites were identified as spoofed/suspicious. Legitimate websites (google.com, github.com) passed all checks with valid certificates from trusted issuers and domain ages over 6000 days. Fake websites failed multiple checks confirming their malicious nature.
