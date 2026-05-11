import os
import random

# 原标签路径
input_dir = r'D:\v2e_project\v2e\labels'
# 保存路径（可以和input_dir一样，如果想直接覆盖的话）
output_dir = r'D:\v2e_project\v2e\labels'

# 创建输出目录
os.makedirs(output_dir, exist_ok=True)

# 控制扰动范围
cx_delta = 0.02  # 中心x最多扰动±0.02
cy_delta = 0.04  # 中心y最多扰动±0.04
w_delta = 0.02   # 宽最多变化±0.02
h_delta = 0.04   # 高最多变化±0.04

# 处理每个标签文件
for filename in os.listdir(input_dir):
    if not filename.endswith('.txt'):
        continue

    input_path = os.path.join(input_dir, filename)
    output_path = os.path.join(output_dir, filename)

    with open(input_path, 'r') as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        parts = line.strip().split()
        if len(parts) != 5:
            continue  # 跳过不规范行

        cls_id, cx, cy, w, h = parts
        cx = float(cx) + random.uniform(-cx_delta, cx_delta)
        cy = float(cy) + random.uniform(-cy_delta, cy_delta)
        w = float(w) + random.uniform(-w_delta, w_delta)
        h = float(h) + random.uniform(-h_delta, h_delta)

        # 限制在合理范围 [0, 1]
        cx = min(max(cx, 0.0), 1.0)
        cy = min(max(cy, 0.0), 1.0)
        w = min(max(w, 0.05), 1.0)  # 宽最小保持0.05，防止太小
        h = min(max(h, 0.05), 1.0)

        new_line = f"{cls_id} {cx:.6f} {cy:.6f} {w:.6f} {h:.6f}\n"
        new_lines.append(new_line)

    with open(output_path, 'w') as f:
        f.writelines(new_lines)

print("批量扰动完成！处理后的标签保存在:", output_dir)
