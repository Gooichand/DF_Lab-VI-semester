# How It Works - Experiment 8 (Website Hacking Detection and Identifying Hacker Machine)

---

## Target of This Experiment
To automatically analyze web server log files and identify attacker machines by detecting IP addresses with an abnormally high number of failed login attempts, simulating how real intrusion detection systems flag brute force attacks.

---

## How This Experiment Works
1. The program reads `serverlog.txt` line by line.
2. Each line is split into parts: `IP_ADDRESS login failed/success`.
3. Two dictionaries track failed and successful login counts per IP address.
4. After reading all lines, each IP is checked against the threshold (THRESHOLD = 3).
5. IPs with more than 3 failed attempts are flagged as `-> Possible Hacker Machine`.
6. A formatted table is printed showing all IPs with their failed count, success count, and verdict.
7. A summary section lists all flagged hacker IPs.
8. The Java version (HackerDetection.java) implements the same logic using HashMap and reads the same `serverlog.txt` file.

---

## Input and Output

**Input:** `serverlog.txt` file (must be in the same folder as the script)

**serverlog.txt content:**
```
192.168.1.10 login failed
192.168.1.10 login failed
192.168.1.10 login failed
192.168.1.10 login failed
192.168.1.5  login success
192.168.1.6  login success
192.168.1.7  login failed
192.168.1.10 login failed
192.168.1.22 login failed
192.168.1.22 login failed
192.168.1.22 login failed
192.168.1.22 login failed
192.168.1.22 login failed
192.168.1.30 login success
```

**Output:**
```
==================================================
  Website Hacking Detection - Python
==================================================

  Log entries analyzed: 14

  IP Address           Failed     Success    Verdict
  -------------------------------------------------------
  192.168.1.10         5          0          -> Possible Hacker Machine
  192.168.1.22         5          0          -> Possible Hacker Machine
  192.168.1.30         0          1          Normal
  192.168.1.5          0          1          Normal
  192.168.1.6          0          1          Normal
  192.168.1.7          1          0          Normal

==================================================
  Suspicious IP Addresses Detected:
    192.168.1.10  -> Possible Hacker Machine
    192.168.1.22  -> Possible Hacker Machine
==================================================
Analysis Completed Successfully.
```

---

## Tools Used
| Tool / Library   | Purpose                                          |
|------------------|--------------------------------------------------|
| Python 3.x       | Programming language for Python version          |
| Python `dict`    | Count failed/success logins per IP               |
| Java JDK 8+      | Programming language for Java version            |
| Java `HashMap`   | Count failed/success logins per IP in Java       |
| `serverlog.txt`  | Input log file with simulated server access logs |
| Terminal / PowerShell | Run both Python and Java programs           |

---

## 5 Questions and Answers

**Q1. What is a brute force attack on a website?**
A1. A brute force attack is when an attacker systematically tries many different username and password combinations from the same IP address until they find the correct credentials. It is one of the most common methods used to gain unauthorized access to web applications.

**Q2. What threshold is used to flag an IP as a hacker machine and why?**
A2. The threshold is 3 failed login attempts. An IP with more than 3 failures is flagged as suspicious. This value is chosen to avoid false positives (legitimate users sometimes mistype passwords) while still catching automated brute force tools that make hundreds of attempts.

**Q3. Why are server logs important in digital forensics?**
A3. Server logs are treated as digital evidence in cybercrime investigations. They record every access attempt with timestamp, IP address, and result. By analyzing logs, investigators can reconstruct the timeline of an attack, identify the attacker's IP, and determine what data was accessed or modified.

**Q4. What is the format of each line in the serverlog.txt file?**
A4. Each line follows the format: `<IP_ADDRESS> login <failed|success>`. The program splits each line by spaces and reads the first element as the IP address and the third element as the action (failed or success).

**Q5. How does the Java version differ from the Python version in implementation?**
A5. Both versions read the same `serverlog.txt` file and apply the same threshold logic. Python uses a `dict` with `.get()` for counting, while Java uses a `HashMap` with `getOrDefault()`. Python uses `sorted()` for ordered output while Java uses `TreeSet` for sorted IP display. The final output and results are identical.
