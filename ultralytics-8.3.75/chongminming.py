import os

# 中文类别到拼音的映射
chinese_to_pinyin = {
    "变道": "biandao",
    "减速慢行": "jiansumanxing",
    "靠边停车": "kaobiantingche",
    "停止": "tingzhi",
    "右转弯": "youzhuanwan",
    "直行": "zhixing",
    "zuozhuanwandai": "zuozhuanwandaizhuan",
    "左转弯": "zuozhuanwan"
}

# 目标文件夹路径
target_dir = r"D:\ultralytics-8.3.75\ultralytics-8.3.75\traffic"

# 支持的扩展名
valid_exts = ['.jpg', '.png', '.jpeg', '.bmp', '.mp4']

# 遍历文件夹
for filename in os.listdir(target_dir):
    old_path = os.path.join(target_dir, filename)

    # 跳过不是文件的项
    if not os.path.isfile(old_path):
        continue

    # 跳过不支持的扩展名
    _, ext = os.path.splitext(filename)
    if ext.lower() not in valid_exts:
        continue

    for zh, py in chinese_to_pinyin.items():
        if filename.startswith(zh):
            new_filename = filename.replace(zh, py, 1)
            new_path = os.path.join(target_dir, new_filename)

            # 防止文件名重复冲突
            if not os.path.exists(new_path):
                os.rename(old_path, new_path)
                print(f"✅ 已重命名: {filename} → {new_filename}")
            else:
                print(f"⚠️ 跳过（文件已存在）: {new_filename}")
            break  # 每个文件只替换一次前缀

print("🎉 所有中文前缀文件名已成功改为拼音！")
