# Experiment 12 - CAPTCHA Generation and Verification (Python GUI)

## What This Does
A Python Tkinter GUI application that generates random CAPTCHA images and verifies user input. Demonstrates how CAPTCHA systems distinguish between human users and automated bots to protect websites from spam and attacks.

## How It Works
- On launch, a random 6-character CAPTCHA is generated (A-Z, 0-9)
- The CAPTCHA text is rendered as an image with:
  - Random background color
  - Noise lines and dots for distortion
  - Each character in a different color and vertical position
- User types the displayed characters in the input box
- On clicking Verify:
  - Input is compared to the generated CAPTCHA (case-insensitive)
  - Match → green success message
  - No match → red failure message
- "New CAPTCHA" button generates a fresh CAPTCHA instantly

## Requirements
```powershell
pip install pillow
```
Pillow is already installed on this system. If not available, the program falls back to a basic canvas rendering automatically.

## How to Run
```powershell
python captcha_gui.py
```

## How to Take Screenshots
1. Run the program — screenshot the CAPTCHA window
2. Type the correct CAPTCHA → click Verify → screenshot the green success message
3. Click New CAPTCHA → type a wrong value → click Verify → screenshot the red failure message

## Expected Output
- GUI window with CAPTCHA image, input field, and two buttons
- Correct input → `[PASS] CAPTCHA Verified Successfully!` in green
- Wrong input → `[FAIL] Incorrect CAPTCHA. Try Again.` in red
- Each new CAPTCHA is different every time

## Key Concepts
- CAPTCHA — Completely Automated Public Turing test to tell Computers and Humans Apart
- Distortion — noise lines and dots make it hard for bots to read the text using OCR
- Pillow (PIL) — Python image processing library used to draw the CAPTCHA image
- Tkinter — Python's built-in GUI library
- Bot Prevention — CAPTCHA stops automated scripts from submitting forms
