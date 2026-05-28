from collections import defaultdict
from datetime import datetime
from alert import send_alert

LOG_FILE = "logs.txt"
THRESHOLD = 5


def detect_bruteforce():
    attempts = defaultdict(int)

    try:
        with open(LOG_FILE, "r") as file:
            for line in file:
                if "FAILED LOGIN" in line:
                    ip = line.split(" - ")[0].strip()
                    attempts[ip] += 1
    except FileNotFoundError:
        print("[ERROR] logs.txt not found")
        return []

    attackers = []

    for ip, count in attempts.items():
        if count >= THRESHOLD:
            attackers.append((ip, count))

    return attackers


def format_alert(results):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    msg = "🚨 Security Alert 🚨\n"
    msg += "------------------------------\n"
    msg += f"Time: {timestamp}\n"
    msg += "Alert Type: Brute Force Attack\n"
    msg += "Severity: HIGH\n"
    msg += "------------------------------\n"

    for ip, count in results:
        msg += f"IP Address       : {ip}\n"
        msg += f"Failed Attempts  : {count}\n"
        msg += "------------------------------\n"

    return msg


def main():
    results = detect_bruteforce()

    if results:
        message = format_alert(results)
        print(message)

        # 🔥 Send Alert
        send_alert(message)

    else:
        print("✅ No threats detected")


if __name__ == "__main__":
    main()