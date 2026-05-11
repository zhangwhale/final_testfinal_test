from ultralytics.data.dataset import YOLODataset
from ultralytics.utils import DEFAULT_CFG

dataset = YOLODataset(
    img_path='D:/gesture_dataset/images/val',
    imgsz=640,
    batch_size=1,
    stride=32,
    hyp=DEFAULT_CFG,
    augment=False,
    rect=True,
    prefix='val: '
)
