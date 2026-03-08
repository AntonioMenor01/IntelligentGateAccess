import cv2
from ultralytics import YOLO

# 1. Cargamos tu modelo entrenado
model = YOLO(r'C:\Users\Antonio\Desktop\Intelligent Gate Access System\runs\detect\lpr_detector_v1\weights\best.pt')

# 2. Inicializamos la webcam (0 es la cámara por defecto del portátil)
cap = cv2.VideoCapture(0)

# Verificamos si la cámara se abrió correctamente
if not cap.isOpened():
    print("Error: No se pudo acceder a la webcam.")
    exit()

print("Presiona 'q' para salir...")

while True:
    # Capturamos frame a frame
    ret, frame = cap.read()
    if not ret:
        break

    # 3. Ejecutamos la detección (usamos stream=True para que sea más eficiente)
    # Ajustamos conf=0.6 para evitar falsos positivos
    results = model(frame, stream=True, conf=0.6)

    # 4. Dibujamos los resultados en el frame
    for r in results:
        annotated_frame = r.plot()  # r.plot() dibuja las cajas y etiquetas automáticamente

    # 5. Mostramos el resultado en una ventana
    cv2.imshow("Sistema de Acceso Inteligente - Detección de Matrículas", annotated_frame)

    # Si presionas 'q', el bucle se rompe
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Limpieza al finalizar
cap.release()
cv2.destroyAllWindows()