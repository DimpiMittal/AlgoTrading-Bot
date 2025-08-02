
import requests
import os

def send_telegram_alert(message):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    try:
       
        safe_message = message.encode("utf-16", "surrogatepass").decode("utf-16")
        requests.post(url, data={"chat_id": chat_id, "text": safe_message})
    except Exception as e:
        print(f"Failed to send Telegram alert: {e}")

