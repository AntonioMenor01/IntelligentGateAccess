import cv2

def crop_license_plate(image_path, box_coords, save_path="temp_crop.jpg"):
    """
    image_path: Ruta a la foto del coche entero.
    box_coords: Lista [x1, y1, x2, y2] que nos dará YOLO.
    """
    img = cv2.imread(image_path)
    if img is None:
        return None

    # Ajustamos las coordenadas a enteros
    x1, y1, x2, y2 = map(int, box_coords)
    
    # Recortamos la imagen usando slicing de numpy (OpenCV)
    # Formato: img[y1:y2, x1:x2]
    cropped_img = img[y1:y2, x1:x2]
    
    # Guardamos el recorte para que el OCR lo lea
    cv2.imwrite(save_path, cropped_img)
    return save_path

print("Utilidades de imagen preparadas.")