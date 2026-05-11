from ultralytics import YOLO
import cv2
import os

# 加载 YOLOv11n-pose 模型进行关键点检测
pose_model = YOLO(r'D:\ultralytics-8.3.75\ultralytics-8.3.75\yolo11n-pose.pt')

# 视频路径
video_dir = r'D:\ultralytics-8.3.75\ultralytics-8.3.75\traffic'
video_list = os.listdir(video_dir)

# 输出标签路径
output_dir = os.path.join(video_dir, 'yolo_labels')
os.makedirs(output_dir, exist_ok=True)

# 手势类别映射
gesture_classes = {
    "biandao": 0,
    "jiansumanxing": 1,
    "kaobiantingche": 2,
    "tingzhi": 3,
    "youzhuanwan": 4,
    "zhixing": 5,
    "zuozhuanwandaizhuan": 6,
    "zuozhuanwan": 7
}

# 遍历视频文件
for video_name in video_list:
    if not video_name.endswith('.mp4'):
        continue

    video_path = os.path.join(video_dir, video_name)
    gesture_label = video_name.split('_')[0]  # 获取文件名前缀
    class_id = gesture_classes.get(gesture_label, -1)
    if class_id == -1:
        print(f"⚠️ 未知手势类别: {video_name}，跳过。")
        continue

    print(f"🚀 正在处理: {video_name}（类别: {gesture_label}）")

    results = pose_model.predict(source=video_path, save=False, show=False, conf=0.5)

    for i, result in enumerate(results):
        frame = result.orig_img
        h, w, _ = frame.shape

        # 生成对应的标签文件路径
        label_file = os.path.join(output_dir, f"{video_name.replace('.mp4', '')}_{i:04d}.txt")

        # 如果标签文件已经存在，跳过这个帧
        if os.path.exists(label_file):
            print(f"🔴 标签文件已存在: {label_file}，跳过标注。")
            continue

        with open(label_file, 'w') as f:
            for bbox in result.boxes.xyxy.cpu().numpy():
                x1, y1, x2, y2 = bbox
                # 转换为 YOLO 格式（x_center, y_center, width, height），归一化
                x_center = ((x1 + x2) / 2) / w
                y_center = ((y1 + y2) / 2) / h
                box_w = (x2 - x1) / w
                box_h = (y2 - y1) / h
                f.write(f"{class_id} {x_center:.6f} {y_center:.6f} {box_w:.6f} {box_h:.6f}\n")

        print(f"✅ 完成: {video_name} - Frame {i:04d}")

print("🎉 所有视频标签生成完毕，格式为 YOLO 检测格式！")
