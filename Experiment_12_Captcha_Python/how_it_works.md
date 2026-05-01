# How It Works - Experiment 12 (CAPTCHA Generation and Verification)

---

## Target of This Experiment
To build a working CAPTCHA system using Python GUI that generates random distorted text images, displays them to the user, and verifies whether the user's input matches the generated text — demonstrating how CAPTCHA prevents automated bots from accessing web services.

---

## How This Experiment Works
1. On program launch, `generate_captcha()` is called automatically.
2. `random.choices()` generates a 6-character random string from uppercase letters (A-Z) and digits (0-9).
3. Pillow creates a 220×70 pixel RGB image with a light random background color.
4. `ImageDraw.Draw()` adds 6 random noise lines and 40 random noise dots to the image for distortion.
5. Each character of the CAPTCHA text is drawn at a random vertical position with a random dark color, spaced randomly (28-34 pixels apart).
6. `ImageFilter.SMOOTH` is applied to slightly blur the image, making it harder for OCR bots.
7. `ImageTk.PhotoImage()` converts the Pillow image to a Tkinter-compatible format and displays it in the Label widget.
8. When the user clicks "Verify", `entry_var.get().strip().upper()` gets the input and compares it to `captcha_text`.
9. Match → green `[PASS]` message; No match → red `[FAIL]` message.
10. "New CAPTCHA" button calls `generate_captcha()` again to create a fresh CAPTCHA.
11. If Pillow is not installed, the program falls back to a basic tkinter Canvas rendering automatically.

---

## Input and Output

**Input:**
- No file input needed.
- User types the characters shown in the CAPTCHA image into the text entry field.
- Click "Verify" to check, or "New CAPTCHA" to generate a new one.

**Output (GUI Window):**
```
+------------------------------------------+
|      CAPTCHA Verification System         |
|                                          |
|  [  A 9 B 7 D 2  ]  <- CAPTCHA image    |
|                                          |
|  [ New CAPTCHA ]                         |
|                                          |
|  Enter CAPTCHA: [ A9B7D2 ]              |
|                                          |
|  [ Verify ]                              |
|                                          |
|  [PASS] CAPTCHA Verified Successfully!  |
|  (shown in green)                        |
+------------------------------------------+
```

**Correct input:** `[PASS] CAPTCHA Verified Successfully!` (green text)
**Wrong input:** `[FAIL] Incorrect CAPTCHA. Try Again.` (red text)

---

## Tools Used
| Tool / Library      | Purpose                                            |
|---------------------|----------------------------------------------------|
| Python 3.x          | Programming language                               |
| `tkinter` module    | Build the GUI window (built-in, no install needed) |
| `Pillow (PIL)`      | Generate distorted CAPTCHA images                  |
| `ImageDraw`         | Draw text, lines, and dots on the image            |
| `ImageFilter`       | Apply smoothing filter for distortion              |
| `ImageTk`           | Convert Pillow image to Tkinter-compatible format  |
| `random` module     | Generate random text, colors, positions            |
| `string` module     | Provide character sets (uppercase + digits)        |

---

## 5 Questions and Answers

**Q1. What does CAPTCHA stand for and what is its purpose?**
A1. CAPTCHA stands for Completely Automated Public Turing test to tell Computers and Humans Apart. Its purpose is to verify that a user is a human and not an automated bot, preventing spam form submissions, fake account creation, brute force login attacks, and automated scraping of websites.

**Q2. Why is distortion added to the CAPTCHA image?**
A2. Distortion (noise lines, dots, random character positions, color variations, and smoothing) makes it difficult for automated OCR (Optical Character Recognition) programs to read the text. Humans can easily read distorted text due to our pattern recognition ability, but bots struggle with it.

**Q3. What is the difference between text CAPTCHA, image CAPTCHA, and reCAPTCHA?**
A3. Text CAPTCHA shows distorted characters that the user must type. Image CAPTCHA asks users to select images matching a description (e.g., "select all traffic lights"). reCAPTCHA (by Google) uses behavioral analysis — tracking mouse movements, typing patterns, and browsing history — to determine if the user is human, often requiring no visible challenge.

**Q4. Why is the user input converted to uppercase before comparison?**
A4. The CAPTCHA text is generated using only uppercase letters (A-Z) and digits (0-9). Converting user input to uppercase with `.upper()` makes the verification case-insensitive, so users can type in lowercase or uppercase and still pass — improving user experience without reducing security.

**Q5. What happens if Pillow is not installed?**
A5. If Pillow is not installed, the `try/except ImportError` block sets `PIL_AVAILABLE = False`. The program then uses a tkinter Canvas fallback that draws the CAPTCHA characters directly using `canvas.create_text()` with random colors and positions. The verification logic remains identical — only the rendering method changes.
