# -*- coding: utf-8 -*-

from ultralytics import YOLO

if __name__ == '__main__':

    # Load a model
    model = YOLO(model=r'D:\ultralytics-8.3.75\ultralytics-8.3.75\yolo11n-pose.pt')
    model.predict(source=r'D:\ultralytics-8.3.75\ultralytics-8.3.75\traffic\004 - Trim15.mp4',
                  save=True,
                  show=True,
                  )




