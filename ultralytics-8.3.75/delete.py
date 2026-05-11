import os

label_dir = r"D:\gesture_dataset\labels\val"

for file in os.listdir(label_dir):
    path = os.path.join(label_dir, file)
    with open(path, 'r') as f:
        lines = f.readlines()

    valid = True
    for line in lines:
        parts = line.strip().split()
        if len(parts) != 5:
            print(f"⚠️ 无效标签：{file} -> {line.strip()}")
            valid = False
            break

    if not valid:
        os.remove(path)
        print(f"🗑️ 已删除无效标签文件：{file}")
