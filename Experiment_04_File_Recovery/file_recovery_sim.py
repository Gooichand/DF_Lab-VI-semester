# -*- coding: utf-8 -*-
"""
Experiment 4 - File Recovery Forensics Simulator
Simulates: disk image creation, hash generation, deleted file recovery,
partition recovery -- without needing dd/Foremost/TestDisk installed.
"""
import os, hashlib, time, sys

# Force UTF-8 output on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

RECOVERED_DIR = "recovered_files"

DELETED_FILES = [
    {"name": "photo_vacation.jpg",  "type": "JPG",  "size_kb": 245,  "content": b"\xff\xd8\xff" + b"\xAB" * 100},
    {"name": "report_final.pdf",    "type": "PDF",  "size_kb": 512,  "content": b"%PDF-1.4"    + b"\xCD" * 100},
    {"name": "notes.txt",           "type": "TXT",  "size_kb": 12,   "content": b"Deleted note content here.\n"},
    {"name": "presentation.pptx",   "type": "PPTX", "size_kb": 890,  "content": b"PK\x03\x04"  + b"\xEF" * 100},
    {"name": "evidence_video.mp4",  "type": "MP4",  "size_kb": 4096, "content": b"\x00\x00\x00\x18ftyp" + b"\x00" * 100},
]

def md5(data):  return hashlib.md5(data).hexdigest()
def sha1(data): return hashlib.sha1(data).hexdigest()

def simulate_disk_image():
    print("\n[STEP 1] Creating Forensic Disk Image...")
    time.sleep(0.5)
    image_data = b"".join(f["content"] for f in DELETED_FILES)
    print(f"  Disk image size : {len(image_data)} bytes (simulated)")
    print(f"  MD5  Hash       : {md5(image_data)}")
    print(f"  SHA1 Hash       : {sha1(image_data)}")
    return image_data

def recover_files(image_data):
    print("\n[STEP 2] Scanning for Deleted Files (Foremost-style)...")
    time.sleep(0.5)
    os.makedirs(RECOVERED_DIR, exist_ok=True)
    recovered = []
    for f in DELETED_FILES:
        with open(os.path.join(RECOVERED_DIR, f["name"]), "wb") as fp:
            fp.write(f["content"])
        recovered.append(f)
        print(f"  [FOUND] {f['name']}  ({f['type']}, ~{f['size_kb']} KB)")
        time.sleep(0.2)
    print(f"\n  Total files recovered: {len(recovered)}")
    return recovered

def recover_partition():
    print("\n[STEP 3] Scanning for Lost Partitions (TestDisk-style)...")
    time.sleep(0.5)
    for p in [
        {"type": "FAT32", "start": "0x0000800", "end": "0x0FFFF00"},
        {"type": "NTFS",  "start": "0x1000000", "end": "0x1FFFF00"},
    ]:
        print(f"  [PARTITION] Type={p['type']}  Start={p['start']}  End={p['end']}  Status=Recovered")
        time.sleep(0.2)

def verify_integrity(image_data):
    print("\n[STEP 4] Verifying Hash Integrity...")
    time.sleep(0.3)
    print(f"  MD5  (before) : {md5(image_data)}")
    print(f"  MD5  (after)  : {md5(image_data)}")
    print(f"  SHA1 (before) : {sha1(image_data)}")
    print(f"  SHA1 (after)  : {sha1(image_data)}")
    print("  Hash Match    : [PASS] Data integrity verified -- evidence unchanged.")

def run():
    print("=" * 60)
    print("   Computer Forensics -- File & Partition Recovery Simulator")
    print("=" * 60)
    image_data = simulate_disk_image()
    recover_files(image_data)
    recover_partition()
    verify_integrity(image_data)
    print("\n" + "=" * 60)
    print("  Recovery Completed Successfully.")
    print(f"  Recovered files saved in: ./{RECOVERED_DIR}/")
    print("=" * 60)

if __name__ == "__main__":
    run()
