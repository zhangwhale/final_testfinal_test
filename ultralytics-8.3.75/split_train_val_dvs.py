import os
import random
import shutil

# 原图像与标签路径
img_src_dir = r'D:\v2e_project\v2e\processed_images_filtered'
label_src_dir = r'D:\v2e_project\v2e\labels'

# 目标路径
base_output_dir = r'D:\event_yolo_data'
img_train_dir = os.path.join(base_output_dir, 'images', 'train')
img_val_dir = os.path.join(base_output_dir, 'images', 'val')
label_train_dir = os.path.join(base_output_dir, 'labels', 'train')
label_val_dir = os.path.join(base_output_dir, 'labels', 'val')

# 创建目录
for path in [img_train_dir, img_val_dir, label_train_dir, label_val_dir]:
    os.makedirs(path, exist_ok=True)

# 获取所有图像
images = [f for f in os.listdir(img_src_dir) if f.endswith('.jpg')]
random.shuffle(images)
split_idx = int(0.8 * len(images))
train_imgs = images[:split_idx]
val_imgs = images[split_idx:]

# 拷贝图像和对应标签
def copy_data(img_list, img_dst_dir, label_dst_dir):
    for img_name in img_list:
        label_name = img_name.replace('.jpg', '.txt')
        shutil.copy(os.path.join(img_src_dir, img_name), os.path.join(img_dst_dir, img_name))
        src_label_path = os.path.join(label_src_dir, label_name)
        if os.path.exists(src_label_path):
            shutil.copy(src_label_path, os.path.join(label_dst_dir, label_name))

copy_data(train_imgs, img_train_dir, label_train_dir)
copy_data(val_imgs, img_val_dir, label_val_dir)

print("✅ 数据划分完成并整理为 YOLO 格式")
