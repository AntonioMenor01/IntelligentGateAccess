import cv2 
import os
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(BASE_DIR, 'data', 'images')
LBL_DIR = os.path.join(BASE_DIR, 'data', 'labels')

# 1. Elegir una imagen al azar que tenga etiqueta
img_name = random.choice(os.listdir(IMG_DIR))
base_name = os.path.splitext(img_name)[0]
lbl_path = os.path.join(LBL_DIR, f"{base_name}.txt")

if os.path.exists(lbl_path):
    img = cv2.imread(os.path.join(IMG_DIR, img_name))
    h, w, _ = img.shape

    with open(lbl_path, 'r') as f:
        # Formato YOLO: class x_center y_center width height
        line = f.readline().split()
        xc, yc, nw, nh = map(float, line[1:])
        
        # Convertir de normalizado a píxeles
        x1 = int((xc - nw/2) * w)
        y1 = int((yc - nh/2) * h)
        x2 = int((xc + nw/2) * w)
        y2 = int((yc + nh/2) * h)

    # Dibujar rectángulo
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
    cv2.imshow("Verificacion de Etiqueta", img)
    print(f"Mostrando: {img_name}. Revisa si el cuadro verde rodea la matricula.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("No se encontró etiqueta para esta imagen.")