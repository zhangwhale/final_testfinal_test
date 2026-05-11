# -*- coding: utf-8 -*-


import warnings
warnings.filterwarnings('ignore')
from ultralytics import YOLO

if __name__ == '__main__':
    #model.load('yolo11n.pt') # 加载预训练权重,改进或者做对比实验时候不建议打开，因为用预训练模型整体精度没有很明显的提升
    model = YOLO(model=r'D:\ultralytics-8.3.75\ultralytics-8.3.75\ultralytics\cfg\models\11\yolo11.yaml')#自己模型的配置文件
    model.train(data=r'D:\gesture_dataset\dataset.yaml',
                imgsz=640,
                epochs=50,#训练50轮
                batch=4,
                workers=0,
                device='0',
                optimizer='SGD',
                close_mosaic=10,
                resume=False,
                project='runs/train',
                name='traffic_gesture_yolov11n-pose',
                single_cls=False,
                cache=False,
                )
