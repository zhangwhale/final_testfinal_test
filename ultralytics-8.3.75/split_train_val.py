import os
import random
import shutil

# 设置随机种子（可选，确保复现一致）
random.seed(42)

# 数据集根目录
base_dir = r'D:\gesture_dataset'

# 路径
img_train_dir = os.path.join(base_dir, 'images', 'train')
lbl_train_dir = os.path.join(base_dir, 'labels', 'train')
img_val_dir = os.path.join(base_dir, 'images', 'val')
lbl_val_dir = os.path.join(base_dir, 'labels', 'val')

# 创建 val 文件夹（如果不存在）
os.makedirs(img_val_dir, exist_ok=True)
os.makedirs(lbl_val_dir, exist_ok=True)

# 图像扩展名
img_extensions = ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']

# 获取有效样本名（图像 + 标签都存在）
image_names = []
for f in os.listdir(img_train_dir):
    name, ext = os.path.splitext(f)
    if ext.lower() in [e.lower() for e in img_extensions]:
        label_path = os.path.join(lbl_train_dir, name + '.txt')
        if os.path.exists(label_path):
            image_names.append(name)

image_names = list(set(image_names))  # 去重

if len(image_names) == 0:
    print("⚠️ 未找到合法的图像-标签对，请检查数据目录。")
    exit()

# 按 20% 进行划分
val_ratio = 0.2
val_count = int(len(image_names) * val_ratio)
val_names = random.sample(image_names, val_count)

moved_images = 0
moved_labels = 0

# 移动图像和标签
for name in val_names:
    # 移动图像
    found_img = False
    for ext in img_extensions:
        src_img = os.path.join(img_train_dir, name + ext)
        dst_img = os.path.join(img_val_dir, name + ext)
        if os.path.exists(src_img):
            shutil.move(src_img, dst_img)
            moved_images += 1
            found_img = True
            break
    if not found_img:
        print(f"⚠️ 找不到图像: {name}，跳过该样本")

    # 移动标签
    src_lbl = os.path.join(lbl_train_dir, name + '.txt')
    dst_lbl = os.path.join(lbl_val_dir, name + '.txt')
    if os.path.exists(src_lbl):
        shutil.move(src_lbl, dst_lbl)
        moved_labels += 1

print(f"\n✅ 验证集划分完成！")
print(f"📊 总样本数：{len(image_names)}")
print(f"📦 移动图像：{moved_images} 张")
print(f"📝 移动标签：{moved_labels} 个")
print(f"🔁 验证集比例：{val_count} / {len(image_names)} ≈ {val_ratio * 100:.0f}%")
