# -*- coding: utf-8 -*-
"""
Experiment 10 - Android Mobile Forensics Simulator
Simulates ADB data extraction + Autopsy-style analysis.
No Android device or ADB required to demonstrate the process.
"""
import os, time, hashlib, sys

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

OUTPUT_DIR = "android_extracted"

DEVICE_INFO = {
    "Device ID"  : "R58M32XXXXX",
    "Model"      : "Samsung Galaxy A52",
    "Android Ver": "12",
    "Serial"     : "ZX1G22XXXX",
    "Status"     : "device",
}

EXTRACTED_DATA = {
    "DCIM/Camera":    ["IMG_20260101_120000.jpg", "IMG_20260102_093000.jpg", "VID_20260103_150000.mp4"],
    "WhatsApp/Media": ["WA_IMG_001.jpg", "WA_AUDIO_001.opus"],
    "Download":       ["document.pdf", "suspicious_apk.apk"],
    "SMS_Database":   ["mmssms.db"],
}

INSTALLED_APPS    = ["com.whatsapp", "com.android.chrome", "com.instagram.android",
                     "com.suspicious.spyware", "com.android.settings", "com.unknown.tracker"]
SUSPICIOUS_APPS   = {"com.suspicious.spyware", "com.unknown.tracker"}

def step_device_connect():
    print("\n[STEP 1] Connecting Android Device via ADB...")
    time.sleep(0.4)
    print("  $ adb devices")
    print("  List of devices attached")
    print(f"  {DEVICE_INFO['Serial']}    device\n")
    for k, v in DEVICE_INFO.items():
        print(f"  {k:<15}: {v}")

def step_extract_files():
    print("\n[STEP 2] Extracting Mobile Data (adb pull simulation)...")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    total = 0
    for folder, files in EXTRACTED_DATA.items():
        dest = os.path.join(OUTPUT_DIR, folder.replace("/", os.sep))
        os.makedirs(dest, exist_ok=True)
        for fname in files:
            with open(os.path.join(dest, fname), "wb") as f:
                f.write(f"[Simulated content of {fname}]\n".encode())
            print(f"  [PULLED] /sdcard/{folder}/{fname}")
            total += 1
            time.sleep(0.1)
    print(f"\n  Total files extracted: {total}")
    print(f"  Saved to: ./{OUTPUT_DIR}/")

def step_list_apps():
    print("\n[STEP 3] Listing Installed Applications...")
    time.sleep(0.3)
    print("  $ adb shell pm list packages\n")
    for app in INSTALLED_APPS:
        flag = "  [!] SUSPICIOUS" if app in SUSPICIOUS_APPS else ""
        print(f"  package:{app}{flag}")

def step_analyze():
    print("\n[STEP 4] Forensic Analysis (Autopsy-style)...")
    time.sleep(0.3)
    findings = []
    for folder, files in EXTRACTED_DATA.items():
        for fname in files:
            if fname.endswith(".apk"):
                findings.append(f"APK file found: {folder}/{fname} -- possible malware")
    for app in INSTALLED_APPS:
        if app in SUSPICIOUS_APPS:
            findings.append(f"Suspicious app installed: {app}")
    if findings:
        print(f"\n  [!] {len(findings)} Forensic Finding(s):")
        for f in findings:
            print(f"      -> {f}")
    else:
        print("  No suspicious findings.")

def step_hash():
    print("\n[STEP 5] Generating Evidence Hash (integrity check)...")
    time.sleep(0.2)
    sample = b"Android forensic evidence data simulation"
    print(f"  MD5  : {hashlib.md5(sample).hexdigest()}")
    print(f"  SHA1 : {hashlib.sha1(sample).hexdigest()}")
    print("  Evidence integrity verified [OK]")

def run():
    print("=" * 60)
    print("  Android Mobile Forensics Simulator")
    print("=" * 60)
    step_device_connect()
    step_extract_files()
    step_list_apps()
    step_analyze()
    step_hash()
    print("\n" + "=" * 60)
    print("  Android Forensic Investigation Completed Successfully.")
    print("=" * 60)

if __name__ == "__main__":
    run()
