# How It Works - Experiment 6 (Network Forensics GUI - Python + Java)

---

## Target of This Experiment
To build a graphical user interface (GUI) application that loads network log files, automatically analyzes them for suspicious activity (failed logins, errors, repeated IPs), and displays a forensic report — making log analysis faster and easier for investigators.

---

## How This Experiment Works
1. The GUI window opens with three buttons: "Open Log File", "Load Sample Log", and "Analyze Logs".
2. Clicking "Load Sample Log" reads `sample_log.txt` from the same folder and displays it in the top text area.
3. Clicking "Open Log File" opens a file browser to select any `.txt` log file.
4. Clicking "Analyze Logs" processes the displayed log content:
   - Each line is checked for the word "failed" → increments failed login counter.
   - Each line is checked for "error", "unauthorized", or "scan" → increments error counter.
   - The IP address at the start of each line is extracted using regex and counted.
   - IPs appearing more than 2 times are flagged as SUSPICIOUS.
5. The forensic report is displayed in the dark-themed green-text results panel.
6. The Java version (NetworkForensics.java) implements identical logic using Swing components.

---

## Input and Output

**Input:**
- Click "Load Sample Log" to load `sample_log.txt` (provided in the folder).
- Or click "Open Log File" to browse and load any custom log file.
- Log file format: `<IP_ADDRESS> <action> <status>` per line.

**Sample Log Content (`sample_log.txt`):**
```
192.168.1.10 login success
192.168.1.11 login failed
192.168.1.12 login failed
192.168.1.12 login failed
192.168.1.12 login failed
192.168.1.13 error: connection timeout
192.168.1.15 error: unauthorized access
```

**Output (in results panel):**
```
=============================================
  FORENSIC ANALYSIS REPORT
=============================================
  Total Log Entries   : 12
  Failed Logins       : 5
  Error/Alert Entries : 3
  Suspicious Total    : 8

  Repeated IPs (possible attackers):
    192.168.1.12  ->  3 attempts  [SUSPICIOUS]
=============================================
```

---

## Tools Used
| Tool / Library      | Purpose                                        |
|---------------------|------------------------------------------------|
| Python 3.x          | Programming language for Python version        |
| `tkinter` module    | Build the Python GUI (built-in, no install)    |
| `scrolledtext`      | Scrollable text area widget in Tkinter         |
| `re` module         | Extract IP addresses using regex               |
| Java JDK 8+         | Programming language for Java version          |
| Java Swing          | Build the Java GUI (built-in with JDK)         |
| `JFileChooser`      | File browser dialog in Java                    |

---

## 5 Questions and Answers

**Q1. What is network forensics?**
A1. Network forensics is the process of capturing, recording, and analyzing network traffic and log files to detect security incidents, identify attackers, and collect digital evidence for investigations. It helps investigators understand what happened on a network during a security breach.

**Q2. What is the significance of repeated failed login attempts from the same IP?**
A2. Repeated failed login attempts from the same IP indicate a brute force attack, where the attacker is systematically trying different passwords to gain unauthorized access. This is one of the most common attack patterns detected in server logs.

**Q3. Why is a GUI application better than a command-line tool for log analysis?**
A3. A GUI application is easier to use for non-technical investigators, allows visual inspection of log contents, provides instant formatted reports, and supports file browsing. It reduces the chance of errors compared to typing complex command-line queries.

**Q4. What is the threshold used to flag an IP as suspicious in this experiment?**
A4. An IP address is flagged as suspicious if it appears more than 2 times in the log file (i.e., 3 or more entries). This threshold can be adjusted in the code to be more or less sensitive depending on the investigation requirements.

**Q5. What is the difference between the Python and Java versions of this application?**
A5. Both versions implement identical functionality — loading log files, analyzing entries, and displaying reports. Python uses Tkinter (built-in GUI library) while Java uses Swing (built-in with JDK). The Python version is simpler to write and run, while the Java version is more suitable for enterprise environments and cross-platform deployment.
