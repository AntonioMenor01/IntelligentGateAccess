import pandas as pd
import os

# 1. Detectar la ruta de la carpeta raíz del proyecto de forma dinámica
# Esto obtiene la carpeta donde está el script y sube un nivel
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 2. Definir las rutas usando el BASE_DIR
csv_path = os.path.join(BASE_DIR, 'raw_data', 'license.csv') # Asegúrate que el nombre sea license.csv
output_dir = os.path.join(BASE_DIR, 'data', 'labels')

print(f"Buscando CSV en: {csv_path}")

if not os.path.exists(csv_path):
    print(f"ERROR: No se encuentra el archivo CSV en {csv_path}")
    print("Asegúrate de que el archivo se llama exactamente igual y está en raw_data.")
else:
    os.makedirs(output_dir, exist_ok=True)
    
    # Intentamos leer el CSV (añado sep=None para que detecte si es coma o punto y coma)
    df = pd.read_csv(csv_path)
    
    for _, row in df.iterrows():
        # Extraer el nombre de la imagen: ../input/license/Cars/car0.jpg -> car0
        img_full_path = row['image_name']
        img_name = os.path.basename(img_full_path)
        base_name = os.path.splitext(img_name)[0]
        
        # Formato YOLO: Clase x_centro y_centro ancho alto
        width = row['bottom_x'] - row['top_x']
        height = row['bottom_y'] - row['top_y']
        x_center = row['top_x'] + (width / 2)
        y_center = row['top_y'] + (height / 2)
        
        # Guardar el .txt
        with open(os.path.join(output_dir, f"{base_name}.txt"), 'w') as f:
            f.write(f"0 {x_center} {y_center} {width} {height}")

    print(f"¡Éxito! Se han generado {len(df)} etiquetas en: {output_dir}")