import os

# 标签文件目录
label_dir = r'D:\ultralytics-8.3.75\ultralytics-8.3.75\traffic\yolo_labels'

# 检查是否存在目录
if not os.path.exists(label_dir):
    print(f"❌ 目录不存在：{label_dir}")
else:
    # 获取标签文件列表
    label_files = [f for f in os.listdir(label_dir) if f.endswith('.txt')]

    if not label_files:
        print(f"⚠️ 标签目录存在，但没有发现 .txt 文件：{label_dir}")
    else:
        print(f"✅ 发现 {len(label_files)} 个标签文件：")
        for name in label_files[:10]:  # 只展示前10个
            print(f" - {name}")
