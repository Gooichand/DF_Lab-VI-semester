# Experiment 10 - Android Mobile Forensics

## What This Does
Simulates a complete Android mobile forensic investigation workflow using ADB (Android Debug Bridge) commands. Demonstrates device connection, data extraction, app analysis, forensic findings, and evidence hash verification — without needing a real Android device.

## How It Works
- Step 1: Simulates ADB device connection and displays device info
- Step 2: Simulates `adb pull` to extract files from DCIM, WhatsApp, Downloads, SMS database — files are actually created in `android_extracted/` folder
- Step 3: Lists installed apps and flags suspicious ones
- Step 4: Performs Autopsy-style forensic analysis — detects APK files and suspicious apps
- Step 5: Generates MD5 and SHA1 hashes for evidence integrity

## How to Run
```powershell
python android_forensics_sim.py
```

## Expected Output
- Device info: Samsung Galaxy A52, Android 12
- 8 files extracted to `android_extracted/` folder
- 2 suspicious apps flagged: com.suspicious.spyware, com.unknown.tracker
- 3 forensic findings including a suspicious APK
- MD5 and SHA1 hash values for evidence integrity

## After Running
Open the `android_extracted/` folder in Windows Explorer to see the extracted folder structure for your screenshot.

## Key Concepts
- ADB (Android Debug Bridge) — tool to communicate with Android devices from PC
- Logical Acquisition — extracting files from device storage without modifying it
- SQLite Database — Android stores SMS, contacts, call logs in .db files
- APK — Android application package; suspicious APKs may be malware
- Autopsy — open-source digital forensics platform used to analyze extracted data
- Chain of Custody — MD5/SHA1 hashes prove evidence integrity
