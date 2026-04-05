# Digital Forensics Lab - Complete Project

## Course Info
- Course: Digital Forensics (17YCF611)
- Programme: Computer Science and Engineering (CSF)
- Year: Third Year (TE)
- Academic Year: 2025-26

---

## Quick Run Reference - All 12 Experiments

### Experiment 1 - Spoofing Detection (Multicore)
```powershell
python Experiment_01_Spoofing_Cpp\spoof.py
```

### Experiment 2 - IP Spoofing Detection
```powershell
python Experiment_02_IP_Spoofing_Wireshark\ip_spoof_simulator.py
```

### Experiment 3 - Web Spoofing Detection
```powershell
python Experiment_03_Web_Spoofing\web_spoof_detect.py
```

### Experiment 4 - File and Partition Recovery
```powershell
python Experiment_04_File_Recovery\file_recovery_sim.py
```

### Experiment 5 - Email Header Analysis
```powershell
python Experiment_05_Email_Header_Python\email_header.py
```
Press ENTER at the prompt to use the built-in sample.

### Experiment 6 - Network Forensics GUI
```powershell
python Experiment_06_Network_GUI_Py_Java\network_forensics.py
```
Java version:
```powershell
cd Experiment_06_Network_GUI_Py_Java
java NetworkForensics
```

### Experiment 7 - Wireless Attack Investigation
```powershell
python Experiment_07_Wireless_Attacks_Py\wireless_attack.py
```

### Experiment 8 - Website Hacking Detection
```powershell
python Experiment_08_Website_Hacking_Detect\hacker_detect.py
```
Java version:
```powershell
cd Experiment_08_Website_Hacking_Detect
java HackerDetection
```

### Experiment 9 - Email Crime Investigation
```powershell
python Experiment_09_Email_Tracking_Cpp\email_track.py
```
Press ENTER at the prompt to use the built-in sample.

### Experiment 10 - Android Mobile Forensics
```powershell
python Experiment_10_Android_Forensics\android_forensics_sim.py
```

### Experiment 11 - Fingerprint Recognition GUI
```powershell
cd Experiment_11_Fingerprint_Java
java FingerprintGUI_NoOpenCV
```

### Experiment 12 - CAPTCHA Generation and Verification
```powershell
python Experiment_12_Captcha_Python\captcha_gui.py
```

---

## Requirements

### Python (all experiments)
- Python 3.x — https://www.python.org
- Pillow (for Experiment 12 only): `pip install pillow`
- All other libraries used are part of Python standard library

### Java (Experiments 6, 8, 11)
- Java JDK 8 or above — https://www.oracle.com/java/technologies/downloads/
- Verify: `java -version` and `javac -version`

### No C++ compiler needed
- Experiments 1 and 9 have been implemented in Python

---

## Experiment Summary

| No | Experiment | Language | Type |
|----|-----------|----------|------|
| 1  | Spoofing Detection - Multicore | Python | Terminal |
| 2  | IP Spoofing Detection | Python | Terminal |
| 3  | Web Spoofing Detection | Python | Terminal |
| 4  | File and Partition Recovery | Python | Terminal |
| 5  | Email Header Analysis | Python | Terminal |
| 6  | Network Forensics Monitor | Python + Java | GUI |
| 7  | Wireless Attack Investigation | Python | Terminal |
| 8  | Website Hacking Detection | Python + Java | Terminal |
| 9  | Email Crime Investigation | Python | Terminal |
| 10 | Android Mobile Forensics | Python | Terminal |
| 11 | Fingerprint Recognition | Java | GUI |
| 12 | CAPTCHA Generation and Verification | Python | GUI |

---

## Folder Structure
```
Digital_Forensics_Lab/
├── Experiment_01_Spoofing_Cpp/
│   ├── spoof.py
│   └── README.md
├── Experiment_02_IP_Spoofing_Wireshark/
│   ├── ip_spoof_simulator.py
│   └── README.md
├── Experiment_03_Web_Spoofing/
│   ├── web_spoof_detect.py
│   └── README.md
├── Experiment_04_File_Recovery/
│   ├── file_recovery_sim.py
│   ├── recovered_files/
│   └── README.md
├── Experiment_05_Email_Header_Python/
│   ├── email_header.py
│   └── README.md
├── Experiment_06_Network_GUI_Py_Java/
│   ├── network_forensics.py
│   ├── NetworkForensics.java
│   ├── sample_log.txt
│   └── README.md
├── Experiment_07_Wireless_Attacks_Py/
│   ├── wireless_attack.py
│   └── README.md
├── Experiment_08_Website_Hacking_Detect/
│   ├── hacker_detect.py
│   ├── HackerDetection.java
│   ├── serverlog.txt
│   └── README.md
├── Experiment_09_Email_Tracking_Cpp/
│   ├── email_track.py
│   └── README.md
├── Experiment_10_Android_Forensics/
│   ├── android_forensics_sim.py
│   ├── android_extracted/
│   └── README.md
├── Experiment_11_Fingerprint_Java/
│   ├── FingerprintGUI_NoOpenCV.java
│   ├── FingerprintGUI.java
│   └── README.md
└── Experiment_12_Captcha_Python/
    ├── captcha_gui.py
    └── README.md
```
