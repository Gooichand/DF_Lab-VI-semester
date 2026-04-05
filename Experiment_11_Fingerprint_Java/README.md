# Experiment 11 - Fingerprint Recognition using Java GUI

## What This Does
A Java Swing GUI application that performs fingerprint image matching to simulate biometric authentication. Compares two fingerprint images using pixel-level similarity analysis and determines if they belong to the same person.

## How It Works
- GUI window opens with two image path fields and Browse buttons
- User selects two fingerprint images (.jpg or .png)
- On clicking "Match Fingerprints":
  - Both images are loaded and displayed as thumbnails
  - Images are scaled to the same size for comparison
  - Pixel-by-pixel comparison is performed
  - Pixels within a tolerance of 30 brightness units are counted as matching
  - Similarity percentage is calculated
  - If similarity >= 70% → Fingerprint Matched
  - If similarity < 70% → Fingerprint Not Matched
- A progress bar shows the similarity percentage

## How to Run
```powershell
cd d:\df-lab\Digital_Forensics_Lab\Experiment_11_Fingerprint_Java
java FingerprintGUI_NoOpenCV
```

## Getting Fingerprint Images for Testing
Download sample images from the SOCOFing dataset:
https://www.kaggle.com/datasets/ruizgara/socofing

Or use any two .jpg images:
- Use the SAME image for both → should show Matched (high %)
- Use TWO DIFFERENT images → should show Not Matched (low %)

Place images in the same folder or browse to them using the GUI buttons.

## Expected Output
- Same image used twice → "Fingerprint Matched [85%+]"
- Different images → "Fingerprint Not Matched [low %]"
- Thumbnails of both images displayed in the GUI

## Files Included
- `FingerprintGUI_NoOpenCV.java` — standalone version, no extra libraries needed
- `FingerprintGUI.java` — OpenCV version (requires OpenCV library setup)

## Key Concepts
- Biometric Authentication — using unique physical traits to verify identity
- Fingerprint Minutiae — unique ridge patterns used for matching
- ORB Algorithm — feature detection algorithm used in the OpenCV version
- Pixel Similarity — comparing image brightness values for basic matching
- Threshold — minimum similarity score required to declare a match
