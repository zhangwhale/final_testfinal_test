import os
import random

# 图像文件夹路径
input_folder = "D:/v2e_project/v2e/processed_images_filtered"
output_folder = "D:/v2e_project/v2e/labels"

# 手势类别与标签编号的映射
gesture_mapping = {
    'biandao': 0,  # 变道
    'jiansumanxing': 1,  # 减速慢行
    'tingzhi': 3,  # 停止
    'kaobiantingche': 2,  # 靠边停车
    'zhixing': 5,  # 直行
    'zuozhuanwan': 6,  # 左转弯
    'zuozhuanwandaizhuan': 7,  # 左转弯待转
    'youzhuanwan': 4  # 右转弯
}

# 创建输出文件夹
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 获取所有图像文件
image_files = sorted([f for f in os.listdir(input_folder) if f.endswith(".jpg")])

# 添加扰动的参数
cx_delta = 0.02  # 中心x最多扰动±0.02
cy_delta = 0.04  # 中心y最多扰动±0.04
w_delta = 0.02  # 宽最多变化±0.02
h_delta = 0.04  # 高最多变化±0.04

for filename in image_files:
    # 提取手势类型和视频编号（图像命名规则：手势_pinyin_视频编号_帧编号.jpg）
    gesture_pinyin, video_number, _ = filename.split('_')[:3]

    # 获取类别编号
    if gesture_pinyin in gesture_mapping:
        gesture_label = gesture_mapping[gesture_pinyin]
    else:
        print(f"未知手势类型: {gesture_pinyin}")
        continue

    # 设置基础的宽度和高度
    base_width = 0.5
    base_height = 0.8
    base_cx = 0.5
    base_cy = 0.5

    # 添加扰动
    cx = base_cx + random.uniform(-cx_delta, cx_delta)
    cy = base_cy + random.uniform(-cy_delta, cy_delta)
    width = base_width + random.uniform(-w_delta, w_delta)
    height = base_height + random.uniform(-h_delta, h_delta)

    # 保证宽度、高度、中心点在合理范围内
    cx = max(0, min(cx, 1))
    cy = max(0, min(cy, 1))
    width = max(0, min(width, 1))
    height = max(0, min(height, 1))

    # 创建标签文件，标签内容为类别编号 + 扰动后的宽度、高度、中心点
    label_file = os.path.join(output_folder, f"{filename.replace('.jpg', '.txt')}")
    with open(label_file, 'w') as f:
        f.write(f"{gesture_label} {cx} {cy} {width} {height}\n")  # 设置中心点和扰动后的宽高

print("标签生成完成！")
