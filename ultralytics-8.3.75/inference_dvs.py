import os
import cv2
from ultralytics import YOLO

# ======================== 配置区域 =========================
model_path = r'D:\ultralytics-8.3.75\ultralytics-8.3.75\runs\train\dvs_gesture_yolov11n_new\weights\best.pt'
dvs_video_dir = r'D:\v2e_project\v2e\event_data'  # 存放 *_dvs.avi 视频的目录
output_dir = r'D:\ultralytics-8.3.75\ultralytics-8.3.75\runs\inference\event_dvs3'  # 推理后的视频输出目录
conf_threshold = 0.25
device = '0'  # 可设为 'cpu' 或 GPU 编号
# ==========================================================

os.makedirs(output_dir, exist_ok=True)
model = YOLO(model_path)

def infer_video(video_path, save_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ 无法打开视频: {video_path}")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    out_writer = cv2.VideoWriter(save_path, cv2.VideoWriter_fourcc(*'XVID'), fps, (width, height))

    frame_idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # 推理一帧
        results = model.predict(source=frame, conf=conf_threshold, device=device, verbose=False)
        annotated_frame = results[0].plot()
        out_writer.write(annotated_frame)

        frame_idx += 1
        if frame_idx % 10 == 0:
            print(f"🧩 [{os.path.basename(video_path)}] 推理帧数: {frame_idx}")

    cap.release()
    out_writer.release()
    print(f"✅ 完成: {os.path.basename(video_path)} → {save_path}")

# 遍历处理目录中的所有 _dvs.avi 文件
for file in os.listdir(dvs_video_dir):
    if file.endswith('_dvs.avi'):
        video_path = os.path.join(dvs_video_dir, file)
        save_path = os.path.join(output_dir, file.replace('_dvs.avi', '_infer.avi'))
        infer_video(video_path, save_path)

print("\n🎉 所有事件视频推理完成！")
