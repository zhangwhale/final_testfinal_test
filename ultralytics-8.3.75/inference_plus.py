import os
import cv2
from ultralytics import YOLO

# 加载模型
model = YOLO("D:/ultralytics-8.3.75/ultralytics-8.3.75/runs/train/dvs_gesture_yolov11n2/weights/best.pt")
model.conf = 0.1  # 👈 设置检测置信度阈值，原本是默认0.25，现在改成0.1

# 类别编号到动作名称的映射（根据你提供的）
gesture_mapping = {
    (0, 1): "biandao",
    (2, 3): "jiansumanxing",
    (4, 5): "kaobiantingche",
    (6, 7): "tingzhi",
    (8, 9): "youzhuanwan",
    (10, 11): "zhixing",
    (12, 13): "zuozhuanwan",
    (14, 15): "zuozhuanwandaizhuan"
}

# 提取单独的编号到命令的快速查找（方便检测单个动作）
id2gesture = {}
for (start, end), gesture in gesture_mapping.items():
    id2gesture[start] = gesture
    id2gesture[end] = gesture

def simplify_sequence(seq):
    """去除连续重复的元素"""
    simplified = []
    for num in seq:
        if len(simplified) == 0 or num != simplified[-1]:
            simplified.append(num)
    return simplified

def detect_gesture(simplified_seq):
    """根据出现的编号，直接确认动作命令"""
    for num in simplified_seq:
        if num in id2gesture:
            return id2gesture[num]
    return "unknown"

def inference_video(video_path, output_dir):
    # 创建输出文件夹
    os.makedirs(output_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Failed to open {video_path}")
        return

    sequence = []  # 保存这一段的类别序列

    frame_id = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # 推理
        results = model.predict(source=frame, verbose=False)
        boxes = results[0].boxes

        if boxes is not None and len(boxes) > 0:
            for box in boxes:
                # 获取box信息
                x, y, w, h = box.xywh[0].cpu().numpy()
                cls = int(box.cls[0].cpu().numpy())
                conf = float(box.conf[0].cpu().numpy())

                # 打印检测到的类别编号和置信度
                print(f"Frame {frame_id}: Detected class {cls} with confidence {conf:.2f}")

                # 保存类别编号到序列
                sequence.append(cls)

                # 可视化：画框和类别
                x1 = int(x - w/2)
                y1 = int(y - h/2)
                x2 = int(x + w/2)
                y2 = int(y + h/2)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                cv2.putText(frame, f"{cls}:{conf:.2f}", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
        else:
            print(f"Frame {frame_id}: no detections")

        # 可选：保存每帧图片（如果需要）
        # save_path = os.path.join(output_dir, f"{frame_id:05d}.jpg")
        # cv2.imwrite(save_path, frame)

        frame_id += 1

    cap.release()

    # 简化序列（去除连续重复）
    simplified_seq = simplify_sequence(sequence)
    print(f"Simplified sequence: {simplified_seq}")

    # 根据简化序列直接确认命令
    gesture = detect_gesture(simplified_seq)
    print(f"Detected Gesture Command: {gesture}")

def process_videos(video_input_path, output_path):
    if os.path.isfile(video_input_path):
        video_files = [video_input_path]
    else:
        video_files = [os.path.join(video_input_path, f) for f in os.listdir(video_input_path)
                       if f.endswith(('.mp4', '.avi', '.mov'))]

    for video_path in video_files:
        video_name = os.path.splitext(os.path.basename(video_path))[0]
        output_dir = os.path.join(output_path, video_name)
        inference_video(video_path, output_dir)

if __name__ == "__main__":
    video_input_path = "D:/v2e_project/v2e/event_data"  # 例: "D:/my_videos/test1.mp4"
    output_path = r'D:\ultralytics-8.3.75\ultralytics-8.3.75\runs\inference\event_dvs2'
    process_videos(video_input_path, output_path)


