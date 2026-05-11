import cv2
import os
import shutil

# 视频路径
video_dir = r'D:\ultralytics-8.3.75\ultralytics-8.3.75\traffic'
# 对应的标签路径（已经生成的YOLO格式标签）
label_dir = os.path.join(video_dir, 'yolo_labels')

# 输出路径（图像与标签最终汇总保存位置）
output_img_dir = r'D:\gesture_dataset\images\train'
output_lbl_dir = r'D:\gesture_dataset\labels\train'
os.makedirs(output_img_dir, exist_ok=True)
os.makedirs(output_lbl_dir, exist_ok=True)

# 遍历视频提取帧 & 复制标签
for video_file in os.listdir(video_dir):
    if not video_file.endswith('.mp4'):
        continue

    video_path = os.path.join(video_dir, video_file)
    cap = cv2.VideoCapture(video_path)

    frame_idx = 0
    video_name = video_file.replace('.mp4', '')

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_name = f"{video_name}_{frame_idx:04d}"
        image_path = os.path.join(output_img_dir, f"{frame_name}.jpg")
        label_path = os.path.join(label_dir, f"{frame_name}.txt")
        target_label_path = os.path.join(output_lbl_dir, f"{frame_name}.txt")

        # 保存图像帧
        cv2.imwrite(image_path, frame)

        # 复制标签（如果存在）
        if os.path.exists(label_path):
            shutil.copy(label_path, target_label_path)
        else:
            # 若没有标签，可以选择跳过图像或写空标签（可选，按需处理）
            print(f"⚠️ 没有标签: {frame_name}.txt")

        frame_idx += 1

    cap.release()
    print(f"✅ {video_name} 处理完毕，共提取 {frame_idx} 帧")

print("🎉 所有图像和标签已整理完毕，准备训练啦！")
