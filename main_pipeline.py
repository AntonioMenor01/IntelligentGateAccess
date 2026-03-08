import cv2
import easyocr
import time
import os
from ultralytics import YOLO
from backend.database import check_plate, log_access
#from bot_telegram.telegram import send_telegram_alert 
from bot_telegram.telegram import send_telegram_photo 


# 1. Configuración
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models', 'best.pt')
model = YOLO(MODEL_PATH)
reader = easyocr.Reader(['es', 'en'], gpu=False)

# VARIABLES DE CONTROL
plate_buffer = {}       
last_logged_times = {}  
REQUIRED_CONFIRMATIONS = 3 
COOLDOWN = 60           

def process_frame(frame):
    global plate_buffer, last_logged_times

    results = model(frame, conf=0.7, verbose=False)
    
    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            roi = frame[y1:y2, x1:x2]
            
            if roi.size > 0:
                gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
                ocr_results = reader.readtext(gray_roi)
                
                for (bbox, text, prob) in ocr_results:
                    clean_text = "".join(e for e in text if e.isalnum()).upper()
                    
                    if len(clean_text) >= 6:
                        plate_buffer[clean_text] = plate_buffer.get(clean_text, 0) + 1
                        
                        if plate_buffer[clean_text] >= REQUIRED_CONFIRMATIONS:
                            user = check_plate(clean_text)
                            current_time = time.time()
                            last_time = last_logged_times.get(clean_text, 0)

                            if user:
                                status_text = f"OK: {user[0]}"
                                color = (0, 255, 0)
                                
                                if (current_time - last_time) > COOLDOWN:
                                    log_access(user[0], clean_text)
                                    #send_telegram_alert(f"🚗 <b>Acceso Concedido</b>\nDueño: {user[0]}\nMatrícula: {clean_text}")
                                    #last_logged_times[clean_text] = current_time
                                    foto_name = f"bot_telegram/capturas/acceso_{clean_text}_{int(time.time())}.jpg"
                                    cv2.imwrite(foto_name, frame) # Guarda lo que ve la cámara
                                    # Enviar la foto en lugar de solo texto
                                    send_telegram_photo(foto_name, f"🚗 <b>Acceso Concedido</b>\nDueño: {user[0]}\nMatrícula: {clean_text}")
                            else:
                                status_text = "DESCONOCIDO"
                                color = (0, 0, 255)
                                
                                if (current_time - last_time) > COOLDOWN:
                                    #send_telegram_alert(f"⚠️ <b>ALERTA</b>\nIntento de entrada no autorizado.\nMatrícula: <code>{clean_text}</code>")
                                    #last_logged_times[clean_text] = current_time

                                    foto_name = f"bot_telegram/capturas/acceso_{clean_text}_{int(time.time())}.jpg"
                                    cv2.imwrite(foto_name, frame) # Guarda lo que ve la cámara
                                    send_telegram_photo(foto_name, f"⚠️ <b>ALERTA</b>\nIntento de entrada no autorizado.\nMatrícula: <code>{clean_text}</code>")
                            
                            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)
                            cv2.putText(frame, status_text, (x1, y1 - 15), 
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
                            
                            plate_buffer[clean_text] = 0

    return frame

# --- LOOP PRINCIPAL ---
cap = cv2.VideoCapture(0)
print("Sistema ACTIVADO con Telegram. Pulsa 'q' para salir.")

try:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            print("Error: No se puede leer de la cámara.")
            break
            
        processed_frame = process_frame(frame)
        cv2.imshow("Sistema de Acceso Inteligente", processed_frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Cerrando por teclado...")
            break

except KeyboardInterrupt:
    print("\n⚠️ Interrupción (Ctrl+C).")

finally:
    # Este bloque asegura que la cámara SE APAGUE siempre
    cap.release()
    cv2.destroyAllWindows()
    print("Recursos liberados correctamente.")