import requests

TOKEN = "8075251142:AAGF8AjHg63hydUi_YMoNIDJ5_MJsqvSHiA"
CHAT_ID = "8105386583"

def send_telegram_alert(message):
    """Envía un mensaje de texto al móvil."""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"Error enviando Telegram: {e}")

def send_telegram_photo(photo_path, caption):
    """Envía una imagen con un texto al móvil."""
    url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
    files = {'photo': open(photo_path, 'rb')}
    payload = {'chat_id': CHAT_ID, 'caption': caption, 'parse_mode': 'HTML'}
    
    try:
        requests.post(url, data=payload, files=files)
    except Exception as e:
        print(f"Error enviando foto: {e}")