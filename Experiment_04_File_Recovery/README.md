# Experiment 4 - Computer Forensics File and Partition Recovery

## What This Does
Simulates a complete forensic file and partition recovery workflow including disk imaging, deleted file recovery, lost partition recovery, and hash-based integrity verification — without needing real forensic tools installed.

## How It Works
- Step 1: Simulates creating a forensic disk image and generates MD5 + SHA1 hashes
- Step 2: Scans the image for deleted files (JPG, PDF, TXT, PPTX, MP4) and recovers them into the `recovered_files/` folder
- Step 3: Scans for lost partitions (FAT32 and NTFS) and recovers them
- Step 4: Re-generates hashes and compares with original to verify data integrity

## How to Run
```powershell
python file_recovery_sim.py
```

## Expected Output
- MD5 and SHA1 hash values printed
- 5 deleted files recovered and saved to `recovered_files/`
- 2 partitions (FAT32, NTFS) recovered
- Hash before and after match — integrity verified

## After Running
Open the `recovered_files/` folder in Windows Explorer to see the recovered files for your screenshot.

## Key Concepts
- Disk Image — exact byte-for-byte copy of storage media
- MD5 / SHA1 — hash functions used to verify evidence integrity
- Foremost — real Linux tool that recovers files by file signature
- TestDisk — real tool for partition recovery
- Chain of Custody — hashes prove evidence was not modified
