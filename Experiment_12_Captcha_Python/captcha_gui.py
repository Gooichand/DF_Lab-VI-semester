# -*- coding: utf-8 -*-
"""
Experiment 12 - CAPTCHA Generation and Verification (Python GUI)
Requires: pip install pillow
Uses tkinter (built-in) + Pillow for image generation.
"""
import tkinter as tk
import random, string, sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

captcha_text = ""

def generate_captcha():
    global captcha_text
    captcha_text = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    if PIL_AVAILABLE:
        _render_pillow()
    else:
        _render_canvas()
    entry_var.set("")
    result_label.config(text="", fg="black")

def _render_pillow():
    W, H = 220, 70
    bg  = (random.randint(220,255), random.randint(220,255), random.randint(220,255))
    img = Image.new("RGB", (W, H), color=bg)
    draw = ImageDraw.Draw(img)
    for _ in range(6):
        draw.line([(random.randint(0,W), random.randint(0,H)),
                   (random.randint(0,W), random.randint(0,H))],
                  fill=(random.randint(100,200),)*3, width=1)
    for _ in range(40):
        draw.point((random.randint(0,W), random.randint(0,H)),
                   fill=(random.randint(0,200),)*3)
    x = 15
    for ch in captcha_text:
        color = (random.randint(0,100), random.randint(0,100), random.randint(0,150))
        draw.text((x, random.randint(10,25)), ch, fill=color)
        x += random.randint(28, 34)
    img = img.filter(ImageFilter.SMOOTH)
    photo = ImageTk.PhotoImage(img)
    captcha_label.config(image=photo, text="")
    captcha_label.image = photo

def _render_canvas():
    canvas.delete("all")
    canvas.config(bg="#f0f0f0")
    for _ in range(5):
        canvas.create_line(random.randint(0,220), random.randint(0,70),
                           random.randint(0,220), random.randint(0,70), fill="gray")
    x = 20
    for ch in captcha_text:
        color = random.choice(["#1a237e","#b71c1c","#1b5e20","#4a148c"])
        canvas.create_text(x, random.randint(20,45), text=ch,
                           font=("Courier", 22, "bold"), fill=color)
        x += 32

def verify_captcha():
    user = entry_var.get().strip().upper()
    if user == captcha_text:
        result_label.config(text="[PASS] CAPTCHA Verified Successfully!", fg="#2e7d32")
    else:
        result_label.config(text="[FAIL] Incorrect CAPTCHA. Try Again.", fg="#c62828")

# GUI
root = tk.Tk()
root.title("CAPTCHA Verification System")
root.geometry("360x340")
root.resizable(False, False)

tk.Label(root, text="CAPTCHA Verification System",
         font=("Arial", 14, "bold")).pack(pady=(12, 4))

if PIL_AVAILABLE:
    captcha_label = tk.Label(root, bd=2, relief="groove")
    captcha_label.pack(pady=6)
    canvas = None
else:
    tk.Label(root, text="(Pillow not installed -- using canvas fallback)",
             fg="gray", font=("Arial", 8)).pack()
    canvas = tk.Canvas(root, width=220, height=70, bg="#f0f0f0", bd=2, relief="groove")
    canvas.pack(pady=6)
    captcha_label = tk.Label(root)

tk.Button(root, text="New CAPTCHA", command=generate_captcha, width=18).pack(pady=4)

tk.Label(root, text="Enter CAPTCHA:").pack()
entry_var = tk.StringVar()
tk.Entry(root, textvariable=entry_var, font=("Courier", 14),
         width=12, justify="center").pack(pady=4)

tk.Button(root, text="Verify", command=verify_captcha,
          bg="#1565c0", fg="white", width=12,
          font=("Arial", 11, "bold")).pack(pady=6)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=4)

generate_captcha()
root.mainloop()
