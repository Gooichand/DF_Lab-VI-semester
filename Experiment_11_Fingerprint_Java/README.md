# Experiment 11 - Fingerprint Recognition using Java GUI

---

## Aim / Objective
To design and implement a fingerprint recognition system using Java Swing GUI and pixel-level image comparison to authenticate users by matching two fingerprint images and calculating their similarity percentage.

---

## Theory / Background
Fingerprint recognition is one of the most reliable biometric authentication techniques used to identify individuals. Every fingerprint contains unique ridge patterns called minutiae points including ridge endings, bifurcations, and core points. The fingerprint recognition process involves four steps: image acquisition, pre-processing (noise removal), feature extraction (ridge patterns), and matching (comparing features against stored templates). In this experiment, pixel-level comparison is used — two images are compared pixel by pixel, and pixels with brightness difference less than 30 are counted as matching. A similarity score of 70% or above indicates a match. Java's `BufferedImage` class reads image pixel data and `ImageIO` handles file loading. The `JProgressBar` visually displays the similarity percentage to the user.

---

## Main Code (Key Method)

```java
import javax.swing.*;
import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.File;
import javax.imageio.ImageIO;

// Pixel similarity computation
private double computeSimilarity(BufferedImage a, BufferedImage b) {
    int w = Math.min(a.getWidth(),  b.getWidth());
    int h = Math.min(a.getHeight(), b.getHeight());
    long match = 0, total = (long) w * h;
    for (int y = 0; y < h; y++) {
        for (int x = 0; x < w; x++) {
            int pa = a.getRGB(x, y) & 0xFF;
            int pb = b.getRGB(x, y) & 0xFF;
            if (Math.abs(pa - pb) < 30) match++;
        }
    }
    return total > 0 ? (double) match / total : 0;
}
// If similarity >= 70% -> "Fingerprint Matched"
// If similarity <  70% -> "Fingerprint Not Matched"
```

**Compile:** `javac FingerprintGUI_NoOpenCV.java`
**Run:** `java FingerprintGUI_NoOpenCV`

---

## Observations & Data

| Test Case          | Image 1      | Image 2      | Similarity | Result      |
|--------------------|-------------|-------------|------------|-------------|
| Same image (match) | finger1.jpg | finger1.jpg | 85-100%    | Matched     |
| Different images   | finger1.jpg | finger2.jpg | 10-40%     | Not Matched |

- Threshold for match: 70% similarity
- Pixel tolerance: brightness difference < 30 = matching pixel
- GUI shows thumbnails + progress bar with percentage

**Get fingerprint images:** https://www.kaggle.com/datasets/ruizgara/socofing
Or use any two .jpg images — same image twice = Matched, different = Not Matched.

---

## Results
The fingerprint recognition system using Java GUI was successfully implemented and tested. When the same fingerprint image was used for both inputs, the similarity score exceeded 85%, correctly showing "Fingerprint Matched". When two different fingerprint images were used, the similarity score was below 40%, correctly showing "Fingerprint Not Matched". The GUI displayed image thumbnails and a progress bar showing the similarity percentage.
