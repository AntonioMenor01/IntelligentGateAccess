from ultralytics import YOLO

# Cargamos TU modelo
model = YOLO(r'C:\Users\Antonio\Desktop\Intelligent Gate Access System\runs\detect\lpr_detector_v1\weights\best.pt')

# Probamos con una imagen (puedes poner una ruta de una foto de tu móvil o internet)
results = model.predict(source='image.png', conf=0.5, save=True)

# Esto te dirá dónde se ha guardado la foto con el recuadro dibujado
print(f"Resultado guardado en: {results[0].save_dir}")