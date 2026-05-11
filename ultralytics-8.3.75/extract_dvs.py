import os
import cv2

# 事件视频目录（上一步输出的事件数据）
event_video_dir = r'D:\v2e_project\v2e\event_data'
# 图像帧输出目录
output_img_dir = r'D:\v2e_project\v2e\processed_images'
os.makedirs(output_img_dir, exist_ok=True)

video_extensions = ('.avi', '.mp4')

for file in os.listdir(event_video_dir):
    if file.endswith('_dvs.avi'):
        video_path = os.path.join(event_video_dir, file)
        video_name = os.path.splitext(file)[0].replace('_dvs', '')
        cap = cv2.VideoCapture(video_path)
        frame_idx = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            # 保存图像
            img_filename = f'{video_name}_{frame_idx:03d}.jpg'
            img_path = os.path.join(output_img_dir, img_filename)
            cv2.imwrite(img_path, frame)
            frame_idx += 1

        cap.release()
        print(f'✅ 提取完毕: {file}，共 {frame_idx} 帧')

print("\n🎉 所有事件图像提取完成！")
