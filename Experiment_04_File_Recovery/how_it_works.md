# How It Works - Experiment 4 (Computer Forensics File and Partition Recovery)

---

## Target of This Experiment
To simulate a complete forensic file and partition recovery workflow — including disk imaging, deleted file recovery, lost partition recovery, and hash-based integrity verification — demonstrating how real forensic tools like dd, Foremost, and TestDisk work.

---

## How This Experiment Works
1. **Step 1 - Disk Image Creation:** The program combines the binary content of 5 deleted files into a single `image_data` byte string, simulating a forensic disk image. MD5 and SHA1 hashes are computed and printed.
2. **Step 2 - File Recovery:** The program scans the image data and writes each file's content to the `recovered_files/` folder using their original names. This simulates Foremost's file signature-based recovery.
3. **Step 3 - Partition Recovery:** Two lost partitions (FAT32 and NTFS) are printed with their start/end addresses, simulating TestDisk's partition table recovery.
4. **Step 4 - Hash Verification:** The MD5 and SHA1 hashes are recomputed and compared with the original values. Since the image data was not modified, hashes match — proving evidence integrity.
5. The `recovered_files/` folder is created on disk and can be opened in Windows Explorer for screenshots.

---

## Input and Output

**Input:**
- No user input required.
- File data (binary content with magic bytes) is hardcoded in the program.

**Output:**
```
============================================================
   Computer Forensics -- File & Partition Recovery Simulator
============================================================

[STEP 1] Creating Forensic Disk Image...
  Disk image size : 450 bytes (simulated)
  MD5  Hash       : f2899da90e4171ab19ff527cf757e7b3
  SHA1 Hash       : 2d9717c4cfb8b5b08bb1b07f26f5d6e5f01506a3

[STEP 2] Scanning for Deleted Files (Foremost-style)...
  [FOUND] photo_vacation.jpg  (JPG, ~245 KB)
  [FOUND] report_final.pdf    (PDF, ~512 KB)
  [FOUND] notes.txt           (TXT, ~12 KB)
  [FOUND] presentation.pptx  (PPTX, ~890 KB)
  [FOUND] evidence_video.mp4  (MP4, ~4096 KB)
  Total files recovered: 5

[STEP 3] Scanning for Lost Partitions (TestDisk-style)...
  [PARTITION] Type=FAT32  Start=0x0000800  End=0x0FFFF00  Status=Recovered
  [PARTITION] Type=NTFS   Start=0x1000000  End=0x1FFFF00  Status=Recovered

[STEP 4] Verifying Hash Integrity...
  MD5  (before) : f2899da90e4171ab19ff527cf757e7b3
  MD5  (after)  : f2899da90e4171ab19ff527cf757e7b3
  Hash Match    : [PASS] Data integrity verified -- evidence unchanged.
```

---

## Tools Used
| Tool / Library      | Purpose                                           |
|---------------------|---------------------------------------------------|
| Python 3.x          | Programming language                              |
| `hashlib` module    | Compute MD5 and SHA1 hash values                  |
| `os` module         | Create directories and write recovered files      |
| `time` module       | Simulate processing delay between steps           |
| dd (Linux)          | Real tool for creating forensic disk images       |
| Foremost (Linux)    | Real tool for file signature-based recovery       |
| TestDisk            | Real tool for partition table recovery            |
| FTK Imager (Windows)| Real tool for disk imaging on Windows             |

---

## 5 Questions and Answers

**Q1. Why are deleted files recoverable from a disk?**
A1. When a file is deleted, only its entry in the file system table (like FAT or MFT) is removed. The actual file data remains in the unallocated disk space until new data overwrites it. Forensic tools scan this unallocated space to recover the data.

**Q2. What is a forensic disk image and why is it used?**
A2. A forensic disk image is an exact byte-for-byte copy of a storage device. It is used so that forensic analysis can be performed on the copy without modifying the original evidence, preserving the chain of custody.

**Q3. What are file signatures (magic bytes) and how are they used in recovery?**
A3. File signatures are unique byte sequences at the start of a file that identify its type. For example, JPG files start with `FF D8 FF` and PDF files start with `%PDF`. Tools like Foremost scan disk images for these signatures to locate and recover deleted files.

**Q4. What is the purpose of MD5 and SHA1 hashing in forensics?**
A4. MD5 and SHA1 generate a unique fixed-length fingerprint of data. If the hash of the disk image before and after analysis is identical, it proves the evidence was not modified during the investigation — this is critical for legal admissibility.

**Q5. What is the difference between FAT32 and NTFS partitions?**
A5. FAT32 is an older file system used in USB drives and older Windows systems with a maximum file size of 4GB. NTFS is the modern Windows file system supporting large files, permissions, encryption, and journaling. Both can be recovered using TestDisk by scanning for their partition signatures.
