# How It Works - Experiment 10 (Android Mobile Forensics)

---

## Target of This Experiment
To simulate a complete Android mobile forensic investigation workflow — device connection, data extraction, app analysis, malware detection, and evidence hash verification — demonstrating how real forensic tools like ADB, Autopsy, and SQLite Browser are used in mobile investigations.

---

## How This Experiment Works
1. **Step 1 - Device Connect:** Simulates `adb devices` command output showing a connected Samsung Galaxy A52 device with its serial number and Android version.
2. **Step 2 - File Extraction:** Simulates `adb pull` commands for each folder (DCIM, WhatsApp, Download, SMS_Database). Actual files are created inside the `android_extracted/` folder on disk.
3. **Step 3 - App Listing:** Simulates `adb shell pm list packages` to list all installed apps. Apps in the SUSPICIOUS_APPS set are flagged with `[!] SUSPICIOUS`.
4. **Step 4 - Forensic Analysis:** Scans extracted files for `.apk` extensions (possible malware) and checks installed apps against the suspicious list. All findings are printed.
5. **Step 5 - Hash Verification:** Computes MD5 and SHA1 hashes of a sample evidence string and prints them to demonstrate evidence integrity verification.
6. After running, the `android_extracted/` folder can be opened in Windows Explorer to show the directory structure.

---

## Input and Output

**Input:**
- No user input required.
- Device info, file list, and app list are all hardcoded in the program.

**Output:**
```
============================================================
  Android Mobile Forensics Simulator
============================================================

[STEP 1] Connecting Android Device via ADB...
  $ adb devices
  List of devices attached
  ZX1G22XXXX    device

  Device ID      : R58M32XXXXX
  Model          : Samsung Galaxy A52
  Android Ver    : 12

[STEP 2] Extracting Mobile Data (adb pull simulation)...
  [PULLED] /sdcard/DCIM/Camera/IMG_20260101_120000.jpg
  [PULLED] /sdcard/Download/suspicious_apk.apk
  Total files extracted: 8

[STEP 3] Listing Installed Applications...
  package:com.whatsapp
  package:com.suspicious.spyware  [!] SUSPICIOUS
  package:com.unknown.tracker     [!] SUSPICIOUS

[STEP 4] Forensic Analysis (Autopsy-style)...
  [!] 3 Forensic Finding(s):
      -> APK file found: Download/suspicious_apk.apk -- possible malware
      -> Suspicious app installed: com.suspicious.spyware
      -> Suspicious app installed: com.unknown.tracker

[STEP 5] Generating Evidence Hash (integrity check)...
  MD5  : 9c2a6e2aa87276f707bf421d338818aa
  SHA1 : 9ff1373a71d5ee90976530fd5e0c56633e832484
  Evidence integrity verified [OK]
```

---

## Tools Used
| Tool / Library      | Purpose                                              |
|---------------------|------------------------------------------------------|
| Python 3.x          | Programming language                                 |
| `os` module         | Create directories and write extracted files         |
| `hashlib` module    | Compute MD5 and SHA1 evidence hashes                 |
| `time` module       | Simulate processing delays between steps             |
| ADB (real tool)     | Android Debug Bridge for real device communication   |
| Autopsy             | Open-source digital forensics platform               |
| SQLite Browser      | View and analyze Android SQLite databases (.db files)|
| FTK Imager          | Create forensic images of mobile storage             |

---

## 5 Questions and Answers

**Q1. What is ADB (Android Debug Bridge) and how is it used in forensics?**
A1. ADB is a command-line tool included in Android Platform Tools that allows communication between a computer and an Android device over USB. In forensics, it is used to list files (`adb shell ls`), extract data (`adb pull`), list installed apps (`adb shell pm list packages`), and access the device shell for deeper investigation.

**Q2. What types of evidence can be found on an Android device?**
A2. Android devices contain: call logs, SMS/MMS messages, contacts, photos and videos (DCIM), WhatsApp/Telegram messages and media, browser history, GPS location data, installed app data, email accounts, and SQLite databases storing app data.

**Q3. What is logical acquisition in mobile forensics?**
A3. Logical acquisition is the process of extracting files and data from a mobile device using the device's own operating system and tools (like ADB). It does not require physical access to the storage chip. It is less invasive than physical acquisition but may not recover deleted data.

**Q4. Why are APK files considered suspicious in a forensic investigation?**
A4. APK (Android Package) files are installation packages for Android apps. Finding an APK in the Downloads folder may indicate the user installed an app from an unknown source (sideloading), which is a common method for installing malware, spyware, or stalkerware on a device.

**Q5. What is the role of SQLite databases in Android forensics?**
A5. Android stores most app data in SQLite databases (.db files). The SMS database (`mmssms.db`) contains all text messages. Contacts are stored in `contacts2.db`. WhatsApp messages are in `msgstore.db`. These databases can be opened with SQLite Browser to read messages, contacts, and other evidence even if the app's UI is not accessible.
