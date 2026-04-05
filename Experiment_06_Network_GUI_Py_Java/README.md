# Experiment 6 - Network Forensics GUI (Python + Java)

## What This Does
A graphical application to load and analyze network log files for forensic investigation. Detects failed logins, errors, unauthorized access attempts, and identifies suspicious IP addresses. Available in both Python (Tkinter) and Java (Swing).

## How It Works
- GUI window opens with buttons: Open Log File, Load Sample Log, Analyze Logs
- Log file contents are displayed in a scrollable text area
- On clicking Analyze, the program:
  - Counts failed login entries
  - Counts error/unauthorized/scan entries
  - Counts how many times each IP appears
  - Flags IPs with more than 2 entries as SUSPICIOUS
- Results shown in a dark-themed output panel

## How to Run

### Python Version
```powershell
python network_forensics.py
```
Click "Load Sample Log" then click "Analyze Logs"

### Java Version
```powershell
cd d:\df-lab\Digital_Forensics_Lab\Experiment_06_Network_GUI_Py_Java
java NetworkForensics
```
Click "Load Sample Log" then click "Analyze Logs"

## Expected Output
- Log contents displayed in top panel
- Forensic report in green text on dark background showing:
  - Total entries, failed logins, errors, suspicious total
  - Suspicious IPs with attempt counts

## Files Included
- `network_forensics.py` — Python Tkinter GUI
- `NetworkForensics.java` — Java Swing GUI
- `sample_log.txt` — Sample log file with 12 entries including suspicious activity

## Key Concepts
- Network Forensics — capturing and analyzing network activity logs
- Log Analysis — automated detection of anomalies in log files
- Tkinter — Python's built-in GUI library
- Java Swing — Java's built-in GUI framework
