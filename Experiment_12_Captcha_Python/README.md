# Experiment 12 - CAPTCHA Generation and Verification (Python GUI)

---

## Aim / Objective
To develop a GUI-based CAPTCHA generation and verification system using Python, Tkinter, and Pillow library to generate random distorted text images and verify user input to distinguish between human users and automated bots.

---

## Theory / Background
CAPTCHA stands for Completely Automated Public Turing test to tell Computers and Humans Apart. It is a security mechanism used on websites to prevent automated bots from submitting forms, creating fake accounts, or performing brute force attacks. A text CAPTCHA generates a random string of characters, renders it as a distorted image with noise (lines and dots), and asks the user to type what they see. Distortion makes it easy for humans to read but difficult for OCR (Optical Character Recognition) bots to decode. Python's `random` and `string` modules generate the random text. Pillow's `ImageDraw` renders the text onto an image with random colors and positions. Tkinter's `Label` widget displays the image in the GUI window. The verification step compares the user's input (converted to uppercase) with the generated CAPTCHA text.

---

## Main Code

```python
import tkinter as tk
import random, string
from PIL import Image, ImageDraw, ImageFilter, ImageTk

captcha_text = ""

def generate_captcha():
    global captcha_text
    captcha_text = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    W, H = 220, 70
    img = Image.new("RGB", (W, H), color=(245, 245, 245))
    draw = ImageDraw.Draw(img)
    for _ in range(6):
        draw.line([(random.randint(0,W), random.randint(0,H)),
                   (random.randint(0,W), random.randint(0,H))],
                  fill=(150,150,150), width=1)
    x = 15
    for ch in captcha_text:
        color = (random.randint(0,100), random.randint(0,100), random.randint(0,150))
        draw.text((x, random.randint(10,25)), ch, fill=color)
        x += random.randint(28, 34)
    img = img.filter(ImageFilter.SMOOTH)
    photo = ImageTk.PhotoImage(img)
    captcha_label.config(image=photo)
    captcha_label.image = photo
    entry_var.set("")
    result_label.config(text="")

def verify_captcha():
    if entry_var.get().strip().upper() == captcha_text:
        result_label.config(text="[PASS] CAPTCHA Verified Successfully!", fg="#2e7d32")
    else:
        result_label.config(text="[FAIL] Incorrect CAPTCHA. Try Again.", fg="#c62828")

root = tk.Tk()
root.title("CAPTCHA Verification System")
root.geometry("360x340")
captcha_label = tk.Label(root, bd=2, relief="groove")
captcha_label.pack(pady=6)
tk.Button(root, text="New CAPTCHA", command=generate_captcha, width=18).pack(pady=4)
tk.Label(root, text="Enter CAPTCHA:").pack()
entry_var = tk.StringVar()
tk.Entry(root, textvariable=entry_var, font=("Courier", 14), width=12, justify="center").pack(pady=4)
tk.Button(root, text="Verify", command=verify_captcha, bg="#1565c0", fg="white", width=12).pack(pady=6)
result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=4)
generate_captcha()
root.mainloop()
```

**Install:** `pip install pillow`
**Run:** `python captcha_gui.py`

---

## Observations & Data

| Test Case        | Generated | User Input | Result                           |
|------------------|-----------|------------|----------------------------------|
| Correct input    | A9B7D2    | A9B7D2     | [PASS] CAPTCHA Verified!         |
| Wrong input      | X4P2K8    | X4P3K8     | [FAIL] Incorrect CAPTCHA.        |
| Case insensitive | MN3K7P    | mn3k7p     | [PASS] CAPTCHA Verified!         |
| New CAPTCHA      | -         | -          | New random 6-char text generated |

- Each CAPTCHA is unique and randomly generated every time
- Input is automatically converted to uppercase before comparison

---

## Results
The CAPTCHA generation and verification system was successfully implemented using Python, Tkinter, and Pillow. The program generated random 6-character CAPTCHA images with noise distortion. Correct user input produced a green success message and incorrect input produced a red failure message. The system correctly handled case-insensitive input. The experiment demonstrates that CAPTCHA is an effective security mechanism to distinguish human users from automated bots.
