from ultralytics import YOLO
import os

# 1. 加载模型（替换为你自己的 best.pt 路径）
model = YOLO(r"runs/train/traffic_gesture_yolov11n-pose/weights/best.pt")

# 2. 设置视频所在目录
video_dir = r"D:\ultralytics-8.3.75\ultralytics-8.3.75\traffic"
output_project = "runs/inference"
output_name = "batch_test"

# 3. 遍历该目录下所有 .mp4 文件
for video_file in os.listdir(video_dir):
    if not video_file.endswith('.mp4'):
        continue

    video_path = os.path.join(video_dir, video_file)

    print(f"🔍 正在推理：{video_file}")

    # 4. 执行推理
    model.predict(
        source=video_path,
        conf=0.25,
        save=True,
        show=False,  # 建议设为 False，防止弹出多个窗口
        save_txt=True,
        save_conf=True,
        imgsz=640,
        project=output_project,
        name=output_name
    )

print("✅ 所有视频推理完毕！结果保存在：", os.path.join(output_project, output_name))
