import warnings
warnings.filterwarnings('ignore')
from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO(model=r'D:\ultralytics-8.3.75\ultralytics-8.3.75\ultralytics\cfg\models\11\yolo11.yaml')
    model.train(
        data=r'D:\event_yolo_data\data.yaml',  # ✅ 使用事件数据
        imgsz=640,
        epochs=50,
        batch=4,
        workers=0,
        device='0',
        optimizer='SGD',
        close_mosaic=10,
        resume=False,
        project='runs/train',
        name='dvs_gesture_yolov11n_new',
        single_cls=False,
        cache=False
    )
