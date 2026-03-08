import requests
import config

TOKEN = config.TELEGRAM_TOKEN
CHAT_ID = config.TELEGRAM_CHAT_ID

def test_manual():
    print("Enviando mensaje de prueba...")
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": "🚀 ¡Prueba desde Python!", "parse_mode": "HTML"}
    
    try:
        response = requests.post(url, data=payload)
        print(f"Estado: {response.status_code}")
        print(f"Respuesta: {response.text}")
        if response.status_code == 200:
            print("¡REVISA TU TELEGRAM!")
        else:
            print("Algo salió mal.")
    except Exception as e:
        print(f"Error de conexión: {e}")

if __name__ == "__main__":
    test_manual()