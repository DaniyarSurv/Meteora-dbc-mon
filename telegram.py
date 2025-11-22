import requests

def send_telegram(token,chat_id,text):
    if not token or not chat_id:
        print("Telegram not configured")
        return
    try:
        url=f"https://api.telegram.org/bot{token}/sendMessage"
        requests.post(url,data={"chat_id":chat_id,"text":text})
    except Exception as e:
        print("Telegram error:",e)
