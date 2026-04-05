"""
Experiment 8 - Website Hacking Detection (Python)
Analyzes server logs to identify hacker machines by IP.
"""
LOGFILE = "serverlog.txt"
THRESHOLD = 3

def run():
    print("=" * 50)
    print("  Website Hacking Detection - Python")
    print("=" * 50)

    try:
        with open(LOGFILE, "r") as f:
            lines = [l.strip() for l in f if l.strip()]
    except FileNotFoundError:
        print(f"Error: '{LOGFILE}' not found.")
        return

    ip_failed  = {}
    ip_success = {}

    for line in lines:
        parts = line.split()
        if len(parts) < 3:
            continue
        ip, action = parts[0], parts[2]
        if action == "failed":
            ip_failed[ip]  = ip_failed.get(ip, 0) + 1
        elif action == "success":
            ip_success[ip] = ip_success.get(ip, 0) + 1

    print(f"\n  Log entries analyzed: {len(lines)}\n")
    print(f"  {'IP Address':<20} {'Failed':<10} {'Success':<10} Verdict")
    print("  " + "-" * 55)

    all_ips = set(ip_failed) | set(ip_success)
    hackers = []
    for ip in sorted(all_ips):
        f = ip_failed.get(ip, 0)
        s = ip_success.get(ip, 0)
        verdict = "-> Possible Hacker Machine" if f > THRESHOLD else "Normal"
        if f > THRESHOLD:
            hackers.append(ip)
        print(f"  {ip:<20} {f:<10} {s:<10} {verdict}")

    print("\n" + "=" * 50)
    if hackers:
        print("  Suspicious IP Addresses Detected:")
        for ip in hackers:
            print(f"    {ip}  -> Possible Hacker Machine")
    else:
        print("  No suspicious activity detected.")
    print("=" * 50)
    print("\nAnalysis Completed Successfully.")

if __name__ == "__main__":
    run()
