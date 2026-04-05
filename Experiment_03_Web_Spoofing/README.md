# Experiment 3 - Web Spoofing Detection and Analysis

## What This Does
Detects fake/spoofed websites by analyzing SSL certificate validity, domain age, issuer trust, and browser warnings. Simulates what a forensic investigator does when checking if a website is legitimate or a phishing site.

## How It Works
- 4 websites are analyzed (2 legitimate, 2 fake)
- Each site is checked for:
  1. SSL certificate expiry date
  2. Whether the issuer is a trusted Certificate Authority
  3. Domain age (newly registered = suspicious)
  4. Browser security warnings
  5. Missing HTTPS
- Sites passing all checks show `Legitimate Website [OK]`
- Sites failing any check show `*** SPOOFED / SUSPICIOUS WEBSITE ***`

## How to Run
```powershell
python web_spoof_detect.py
```

## Expected Output
- google.com and github.com → `Legitimate Website [OK]`
- fakebank-login.com → SPOOFED (5 issues listed)
- secure-paypal-login.net → SPOOFED (4 issues listed)

## Key Concepts
- SSL Certificate — proves website identity; expired = untrusted
- Domain Age — phishing sites are usually registered days before an attack
- Trusted Issuers — Google Trust Services, DigiCert, Let's Encrypt are trusted CAs
- HTTPS — absence of HTTPS means data is sent unencrypted
