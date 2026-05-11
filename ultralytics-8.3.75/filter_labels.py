# filter_labels.py
import os

# 配置路径
original_label_dir = r'D:\your_dataset\labels\train'    # 原标签目录
filtered_label_dir = r'D:\your_dataset\labels\train_filtered'  # 新保存目录

os.makedirs(filtered_label_dir, exist_ok=True)

# 筛选参数
center_thresh = 0.3   # 中心区阈值（0.5 ± 0.3）
min_area_thresh = 0.02  # 最小面积占比阈值（2%）

for label_file in os.listdir(original_label_dir):
    if not label_file.endswith('.txt'):
        continue

    src_path = os.path.join(original_label_dir, label_file)
    dst_path = os.path.join(filtered_label_dir, label_file)

    with open(src_path, 'r') as f:
        lines = f.readlines()

    filtered_lines = []
    for line in lines:
        parts = line.strip().split()
        if len(parts) != 5:
            continue
        cls, cx, cy, w, h = parts
        cx, cy, w, h = map(float, (cx, cy, w, h))

        # 中心筛选
        if abs(cx - 0.5) > center_thresh or abs(cy - 0.5) > center_thresh:
            continue

        # 面积筛选
        if w * h < min_area_thresh:
            continue

        filtered_lines.append(line)

    with open(dst_path, 'w') as f:
        f.writelines(filtered_lines)

print('✅ 标签筛选完成！保存到:', filtered_label_dir)
