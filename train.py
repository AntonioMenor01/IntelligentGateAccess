from ultralytics import YOLO

def start_training():
    # 1. Cargamos el modelo base (YOLOv8 Nano - rápido y ligero)
    model = YOLO('yolov8n.pt')

    # 2. Entrenamos con tus 237 imágenes
    # imgsz=640 es el estándar, epochs=100 es suficiente para empezar
    model.train(
        data='dataset.yaml', 
        epochs=100, 
        imgsz=640, 
        batch=16,
        name='lpr_detector_v1'
    )

if __name__ == '__main__':
    start_training()