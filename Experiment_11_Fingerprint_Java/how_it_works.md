# How It Works - Experiment 11 (Fingerprint Recognition using Java GUI)

---

## Target of This Experiment
To implement a biometric fingerprint authentication system using Java Swing GUI that compares two fingerprint images using pixel-level similarity analysis and determines if they belong to the same person, simulating real fingerprint matching used in security and forensic systems.

---

## How This Experiment Works
1. The Java Swing GUI window opens with two text fields (defaulting to finger1.jpg and finger2.jpg) and Browse buttons.
2. The user selects two fingerprint image files using the Browse buttons or types the file paths directly.
3. On clicking "Match Fingerprints":
   - Both image files are loaded using `ImageIO.read()` into `BufferedImage` objects.
   - Thumbnails (150x150 pixels) of both images are displayed in the GUI.
   - The `computeSimilarity()` method compares the images pixel by pixel.
   - For each pixel position, the blue channel brightness value (0-255) is extracted using `getRGB() & 0xFF`.
   - If the absolute difference between the two pixels is less than 30, they are counted as matching.
   - The similarity score = (matching pixels / total pixels) × 100%.
4. If similarity >= 70% → "Fingerprint Matched" shown in green.
5. If similarity < 70% → "Fingerprint Not Matched" shown in red.
6. The JProgressBar updates to show the exact similarity percentage.

---

## Input and Output

**Input:**
- Two fingerprint image files (.jpg or .png format).
- Use the Browse buttons to select files, or type paths directly in the text fields.
- For a guaranteed match: use the same image file for both inputs.
- For a non-match: use two different fingerprint images.

**Get sample images from:** https://www.kaggle.com/datasets/ruizgara/socofing

**Output (GUI):**
```
[Fingerprint 1 thumbnail]    [Fingerprint 2 thumbnail]

Progress Bar: [=============================] Similarity: 87%

Fingerprint Matched  (87% similarity)   <- shown in green

-- OR --

Progress Bar: [=======                      ] Similarity: 23%

Fingerprint Not Matched  (23% similarity)  <- shown in red
```

---

## Tools Used
| Tool / Library       | Purpose                                           |
|----------------------|---------------------------------------------------|
| Java JDK 8+          | Programming language                              |
| Java Swing           | Build the GUI (JFrame, JButton, JLabel, etc.)     |
| `BufferedImage`      | Read and process image pixel data                 |
| `ImageIO`            | Load image files from disk                        |
| `JProgressBar`       | Display similarity percentage visually            |
| `JFileChooser`       | File browser dialog for selecting images          |
| SOCOFing Dataset     | Source of fingerprint images for testing          |
| OpenCV (optional)    | Advanced feature-based matching (FingerprintGUI.java) |

---

## 5 Questions and Answers

**Q1. What is biometric authentication and why is fingerprint recognition reliable?**
A1. Biometric authentication uses unique physical or behavioral characteristics to verify identity. Fingerprint recognition is reliable because every person's fingerprint has unique ridge patterns (minutiae points) that remain unchanged throughout their lifetime and are extremely difficult to forge.

**Q2. What are minutiae points in fingerprint recognition?**
A2. Minutiae points are specific features in a fingerprint's ridge pattern used for matching. The main types are: ridge endings (where a ridge stops), ridge bifurcations (where a ridge splits into two), and core points (the center of the fingerprint pattern). These points are unique to each individual.

**Q3. What is the pixel similarity method used in this experiment?**
A3. The pixel similarity method compares two images pixel by pixel. For each pixel position, the brightness value (0-255) is extracted from both images. If the absolute difference is less than 30 (tolerance), the pixels are counted as matching. The final score is (matching pixels / total pixels) × 100%. A score ≥ 70% indicates a match.

**Q4. What is the SOCOFing dataset and why is it used?**
A4. SOCOFing (Sokoto Coventry Fingerprint Dataset) is a publicly available dataset containing 6000 fingerprint images from 600 individuals, including real and altered fingerprints. It is widely used in biometric research and forensic studies. It provides standardized fingerprint images for testing recognition algorithms.

**Q5. What is the difference between FingerprintGUI.java and FingerprintGUI_NoOpenCV.java?**
A5. `FingerprintGUI_NoOpenCV.java` uses pixel-level comparison (no external libraries needed) and works immediately after compiling. `FingerprintGUI.java` uses OpenCV's ORB (Oriented FAST and Rotated BRIEF) algorithm which extracts keypoints and descriptors for more accurate feature-based matching, but requires the OpenCV Java library to be installed and configured separately.
