import requests

# 🔴 ضع بيانات Telegram هنا
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

def send_alert(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    try:
        response = requests.post(url, data=data)

        if response.status_code == 200:
            print("[+] Alert sent successfully")
        else:
            print("[!] Failed to send alert")

    except Exception as e:
        print(f"[ERROR] {e}")
        