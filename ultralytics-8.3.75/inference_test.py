# inference_test.py

from ultralytics import YOLO

if __name__ == '__main__':
    # 加载训练好的模型路径
    model = YOLO(r"runs/train/traffic_gesture_yolov11n-pose5/weights/best.pt")

    # 推理：测试视频路径
    model.predict(
        source=r"D:\ultralytics-8.3.75\ultralytics-8.3.75\traffic\tingzhi_001.mp4",  # 换成你要推理的视频
        conf=0.25,
        save=True,
        show=True,
        save_txt=True,
        save_conf=True,
        imgsz=640,
    )
