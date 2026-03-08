import easyocr
import os

def test_reader():
    # Inicializamos el lector en español/inglés
    reader = easyocr.Reader(['es', 'en']) 
    
    # Busca una imagen de una matrícula que tengas por ahí
    # Ajusta esta ruta a una imagen real de tu carpeta extra_plates
    img_path = "../raw_data/extra_plates/train/00LH2877.png" 
    
    if not os.path.exists(img_path):
        print(f"No encuentro la imagen en {img_path}")
        return

    # Leer el texto
    result = reader.readtext(img_path)

    for (bbox, text, prob) in result:
        print(f"Texto detectado: {text} (Confianza: {prob:.2f})")

if __name__ == "__main__":
    test_reader()