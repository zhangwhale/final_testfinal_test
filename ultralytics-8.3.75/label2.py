import os

# 保留的帧范围定义，每个 zuozhuanwandaizhuan 视频对应一个列表，表示要保留哪些帧区间
keep_ranges = {
    'zuozhuanwandaizhuan_001': [
        (85, 87), (92, 94), (99, 100), (105, 107), (112, 113), (118, 120),
        (125, 126), (132, 138), (145, 145), (151, 153), (158, 160), (165, 166),
        (171, 172), (178, 179), (185, 185), (191, 191)
    ],
    'zuozhuanwandaizhuan_002': [
        (0, 1), (6, 8), (13, 15), (19, 21), (26, 26), (32, 32), (39, 39),
        (40, 40), (45, 46), (52, 53), (58, 59), (65, 67), (71, 73), (78, 81),
        (84, 86), (91, 92), (98, 104)
    ],
    'zuozhuanwandaizhuan_003': [
        (45, 46), (52, 54), (58, 61), (65, 67), (71, 73), (78, 80), (85, 86),
        (91, 92), (98, 98), (104, 104), (111, 112), (118, 119), (124, 125),
        (131, 132), (137, 139), (144, 146), (150, 153), (157, 160), (163, 165),
        (170, 171), (177, 177)
    ],
    'zuozhuanwandaizhuan_004': [
        (92, 94), (98, 100), (105, 108), (112, 114), (118, 119), (125, 126),
        (132, 133), (138, 138), (145, 145), (151, 152), (158, 161), (164, 168),
        (171, 174), (178, 179), (184, 185), (191, 191)
    ],
    'zuozhuanwandaizhuan_005': [
        (12, 13), (19, 20), (25, 27), (31, 34), (38, 40), (44, 48), (51, 53),
        (57, 59), (64, 65), (70, 72), (77, 78), (83, 85), (90, 92), (96, 98),
        (102, 104), (109, 110), (116, 116), (128, 129)
    ],
    'zuozhuanwandaizhuan_006': [
        (58, 59), (65, 66), (71, 72), (78, 79), (85, 86), (91, 92), (98, 99),
        (104, 104), (111, 111), (117, 118), (124, 125), (130, 132), (137, 139),
        (143, 145), (150, 151), (157, 164)
    ]
}

# 设置标签文件夹路径
labels_dir = r'D:\v2e_project\v2e\labels'   # ⚡请把这里改成你的标签路径，例如：D:\event_yolo_dataset\labels\train

# 遍历标签文件夹下的所有txt文件
for file_name in os.listdir(labels_dir):
    if not file_name.endswith('.txt'):
        continue  # 如果不是txt文件就跳过
    if not file_name.startswith('zuozhuanwandaizhuan'):
        continue  # 只处理 zuozhuanwandaizhuan 开头的文件

    file_path = os.path.join(labels_dir, file_name)

    # 解析出视频编号和帧编号
    name_parts = file_name.replace('.txt', '').split('_')
    video_name = f'{name_parts[0]}_{name_parts[1]}'  # 例如 zuozhuanwandaizhuan_001
    frame_id = int(name_parts[2])                    # 帧编号（整数）

    # 读取当前标签文件的所有行
    with open(file_path, 'r') as f:
        lines = f.readlines()

    # 确定当前帧是否在要保留的范围内
    keep = False
    if video_name in keep_ranges:
        for start, end in keep_ranges[video_name]:
            if start <= frame_id <= end:
                keep = True
                break

    # 根据是否保留，修改标签内容
    new_lines = []
    for line in lines:
        parts = line.strip().split()
        if not parts:
            continue
        if keep:
            new_lines.append(line.strip())  # 保持原类别
        else:
            parts[0] = '16'                 # 改为类别16
            new_lines.append(' '.join(parts))

    # 保存修改后的标签
    with open(file_path, 'w') as f:
        f.write('\n'.join(new_lines) + '\n')

print('✅ 标签处理完成！')
