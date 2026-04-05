"""
Experiment 6 - Network Forensics Monitor (Python GUI)
Uses only tkinter — no external pip installs needed.
"""
import tkinter as tk
from tkinter import filedialog, scrolledtext
import re

def open_log():
    path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if path:
        with open(path, "r") as f:
            content = f.read()
        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, content)
        status_var.set(f"Loaded: {path}")

def analyze_logs():
    data = text_area.get("1.0", tk.END)
    lines = [l for l in data.splitlines() if l.strip()]

    suspicious, failed, errors = 0, 0, 0
    ip_counts = {}

    for line in lines:
        lower = line.lower()
        ip_match = re.match(r"(\d+\.\d+\.\d+\.\d+)", line)
        if ip_match:
            ip = ip_match.group(1)
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

        if "failed" in lower:
            failed += 1
            suspicious += 1
        if "error" in lower or "unauthorized" in lower or "scan" in lower:
            errors += 1
            suspicious += 1

    # Build report
    report = f"\n{'='*45}\n  FORENSIC ANALYSIS REPORT\n{'='*45}\n"
    report += f"  Total Log Entries   : {len(lines)}\n"
    report += f"  Failed Logins       : {failed}\n"
    report += f"  Error/Alert Entries : {errors}\n"
    report += f"  Suspicious Total    : {suspicious}\n\n"
    report += "  Repeated IPs (possible attackers):\n"

    flagged = {ip: c for ip, c in ip_counts.items() if c > 2}
    if flagged:
        for ip, c in flagged.items():
            report += f"    {ip}  ->  {c} attempts  [SUSPICIOUS]\n"
    else:
        report += "    None detected.\n"
    report += "="*45

    result_text.config(state=tk.NORMAL)
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, report)
    result_text.config(state=tk.DISABLED)

def load_sample():
    try:
        with open("sample_log.txt", "r") as f:
            content = f.read()
        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, content)
        status_var.set("Loaded: sample_log.txt")
    except FileNotFoundError:
        status_var.set("sample_log.txt not found in current directory.")

root = tk.Tk()
root.title("Network Forensics Monitor - Python GUI")
root.geometry("700x550")
root.resizable(False, False)

# Top buttons
btn_frame = tk.Frame(root, pady=5)
btn_frame.pack(fill=tk.X)
tk.Button(btn_frame, text="Open Log File", width=15, command=open_log).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Load Sample Log", width=15, command=load_sample).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Analyze Logs", width=15, bg="#2196F3", fg="white", command=analyze_logs).pack(side=tk.LEFT, padx=5)

# Log display
tk.Label(root, text="Log Contents:", anchor="w").pack(fill=tk.X, padx=5)
text_area = scrolledtext.ScrolledText(root, height=12, font=("Courier", 10))
text_area.pack(fill=tk.BOTH, padx=5, pady=2)

# Results
tk.Label(root, text="Analysis Results:", anchor="w").pack(fill=tk.X, padx=5)
result_text = scrolledtext.ScrolledText(root, height=10, font=("Courier", 10), bg="#1e1e1e", fg="#00ff00")
result_text.pack(fill=tk.BOTH, padx=5, pady=2)
result_text.config(state=tk.DISABLED)

# Status bar
status_var = tk.StringVar(value="Ready. Open a log file or load sample.")
tk.Label(root, textvariable=status_var, relief=tk.SUNKEN, anchor="w").pack(fill=tk.X, side=tk.BOTTOM)

root.mainloop()
