# How It Works - Experiment 3 (Web Spoofing Detection and Analysis)

---

## Target of This Experiment
To automatically identify fake/phishing websites by checking SSL certificate details, domain age, issuer trust, and HTTPS usage — simulating what a forensic investigator does when verifying whether a website is legitimate or malicious.

---

## How This Experiment Works
1. A list of 4 websites is defined — 2 legitimate (google.com, github.com) and 2 fake (fakebank-login.com, secure-paypal-login.net).
2. Each website has attributes: URL, SSL issuer, certificate valid_to date, domain age in days, and browser_warning flag.
3. The `analyze()` function checks 5 conditions for each site:
   - SSL certificate expiry date is in the past → EXPIRED
   - Issuer is not in the trusted CA set → Untrusted Issuer
   - Domain age < 30 days → Newly registered (suspicious)
   - Browser warning flag is True → Security Warning active
   - URL does not start with "https" → No HTTPS
4. If any issues are found, the site is flagged as `*** SPOOFED / SUSPICIOUS ***`.
5. If no issues are found, the site is marked as `Legitimate Website [OK]`.
6. All issues are listed below each flagged site for detailed analysis.

---

## Input and Output

**Input:**
- No user input required.
- Website data is hardcoded in the SITES list.

**Output:**
```
URL        : https://www.google.com
Issuer     : Google Trust Services LLC
Valid To   : 2027-01-01
Domain Age : 9000 days
Status     : Legitimate Website [OK]
------------------------------------------------------------
URL        : http://fakebank-login.com
Issuer     : Unknown
Valid To   : 2024-06-03
Domain Age : 2 days
Status     : *** SPOOFED / SUSPICIOUS WEBSITE ***
  [!] SSL Certificate EXPIRED
  [!] Untrusted Issuer: Unknown
  [!] Domain Age: 2 day(s) - Newly registered
  [!] Browser Security Warning active
  [!] No HTTPS - Insecure connection
```

---

## Tools Used
| Tool / Library    | Purpose                                          |
|-------------------|--------------------------------------------------|
| Python 3.x        | Programming language                             |
| `datetime` module | Compare SSL certificate expiry with today's date |
| Terminal / PowerShell | Run the Python script                        |
| OpenSSL (optional)| Live SSL certificate verification from terminal  |
| WHOIS (optional)  | Check real domain registration age              |

---

## 5 Questions and Answers

**Q1. What is web spoofing (phishing)?**
A1. Web spoofing is an attack where a fake website is created to look identical to a legitimate website (like a bank or email login page) to trick users into entering their credentials, which are then stolen by the attacker.

**Q2. What is an SSL certificate and why is it important?**
A2. An SSL certificate is a digital certificate issued by a trusted Certificate Authority (CA) that verifies a website's identity and enables encrypted HTTPS connections. An expired or untrusted SSL certificate means the website cannot be verified as genuine.

**Q3. Why is domain age an important indicator of phishing?**
A3. Phishing websites are usually created just days before an attack and taken down quickly to avoid detection. A domain registered less than 30 days ago is highly suspicious, especially if it mimics a well-known brand name.

**Q4. What are trusted Certificate Authorities (CAs)?**
A4. Trusted CAs are organizations authorized to issue SSL certificates. Examples include Google Trust Services LLC, DigiCert Inc, Let's Encrypt, and Comodo CA. Certificates from unknown or self-signed authorities are not trusted by browsers.

**Q5. How can you check a website's SSL certificate manually?**
A5. In a browser, click the lock icon in the address bar and select "Certificate" or "View Certificate" to see the issuer, validity dates, and subject. On Linux/Windows terminal, use: `openssl s_client -connect example.com:443` to view the full certificate chain.
