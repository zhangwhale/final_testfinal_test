import os
import shutil

# 根目录
dataset_dir = r"D:\gesture_dataset"

# 路径
image_val_dir = os.path.join(dataset_dir, "images", "val")
label_val_dir = os.path.join(dataset_dir, "labels", "val")
image_train_dir = os.path.join(dataset_dir, "images", "train")
label_train_dir = os.path.join(dataset_dir, "labels", "train")

# 创建 train 文件夹（如果不存在）
os.makedirs(image_train_dir, exist_ok=True)
os.makedirs(label_train_dir, exist_ok=True)

# 移动 val 中的图像到 train
moved_images = 0
if os.path.exists(image_val_dir):
    for file in os.listdir(image_val_dir):
        src = os.path.join(image_val_dir, file)
        dst = os.path.join(image_train_dir, file)
        if not os.path.exists(dst):
            shutil.move(src, dst)
            moved_images += 1
    os.rmdir(image_val_dir)

# 移动 val 中的标签到 train
moved_labels = 0
if os.path.exists(label_val_dir):
    for file in os.listdir(label_val_dir):
        src = os.path.join(label_val_dir, file)
        dst = os.path.join(label_train_dir, file)
        if not os.path.exists(dst):
            shutil.move(src, dst)
            moved_labels += 1
    os.rmdir(label_val_dir)

# 输出信息
print(f"✅ 合并完成，共移动 {moved_images} 张图像 和 {moved_labels} 个标签文件。")
