import cv2
import os
import numpy as np

# 输入图像文件夹路径
input_folder = "D:/v2e_project/v2e/processed_images"
output_folder = "D:/v2e_project/v2e/processed_images_filtered"

# 创建输出文件夹
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 获取所有图像文件名
image_files = sorted([f for f in os.listdir(input_folder) if f.endswith(".jpg")])

# 读取第一帧图像并转换为灰度图
prev_img = cv2.imread(os.path.join(input_folder, image_files[0]))
prev_img_gray = cv2.cvtColor(prev_img, cv2.COLOR_BGR2GRAY)

# 设置光流的差异阈值
MOVEMENT_THRESHOLD = 10000  # 这个阈值可以调整

for i in range(1, len(image_files)):
    # 读取当前帧图像并转换为灰度图
    img = cv2.imread(os.path.join(input_folder, image_files[i]))
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 计算光流（相邻帧之间的运动）
    flow = cv2.calcOpticalFlowFarneback(prev_img_gray, img_gray, None, 0.5, 3, 15, 3, 5, 1.2, 0)

    # 计算光流的绝对值（表示运动量）
    magnitude, _ = cv2.cartToPolar(flow[..., 0], flow[..., 1])

    # 计算光流的总运动量
    movement_sum = np.sum(magnitude)

    # 如果总运动量小于阈值，认为图像变化不大，跳过该图像
    if movement_sum < MOVEMENT_THRESHOLD:
        print(f"Skipping {image_files[i]} due to small movement.")
        continue

    # 如果有明显变化，则保存该图像
    cv2.imwrite(os.path.join(output_folder, image_files[i]), img)
    prev_img_gray = img_gray  # 更新上一帧图像

print("Processing complete.")
