import os
from tqdm import tqdm

# 标签映射配置（你提供的）
gesture_ranges = {
    "biandao_001": [[66, 100, 0], [101, 147, 1], [148, 180, 0]],
    "biandao_002": [[26, 60, 0], [61, 105, 1], [106, 132, 0]],
    "biandao_003": [[125, 184, 0], [185, 258, 1], [259, 284, 0]],
    "biandao_004": [[262, 289, 0], [290, 341, 1], [342, 374, 0]],
    "biandao_005": [[124, 151, 0], [152, 210, 1], [211, 236, 0]],
    "biandao_006": [[216, 237, 0], [238, 269, 1], [270, 302, 0]],
    "biandao_007": [[118, 145, 0], [146, 197, 1], [197, 223, 0]],
    "jiansumanxing_001": [[145, 184, 2], [185, 218, 3], [218, 263, 2]],
    "jiansumanxing_002": [[14, 66, 2], [67, 112, 3], [113, 139, 2]],
    "jiansumanxing_003": [[145, 185, 2], [186, 239, 3], [240, 264, 2]],
    "jiansumanxing_004": [[32, 65, 2], [66, 124, 3], [125, 151, 2]],
    "jiansumanxing_005": [[59, 92, 2], [93, 157, 3], [158, 184, 2]],
    "jiansumanxing_006": [[0, 26, 2], [27, 91, 3], [92, 111, 2]],
    "kaobiantingche_001": [[142, 175, 4], [176, 221, 5], [222, 247, 4]],
    "kaobiantingche_002": [[250, 270, 4], [271, 336, 5], [337, 369, 4]],
    "kaobiantingche_003": [[137, 189, 4], [190, 242, 5], [243, 268, 4]],
    "kaobiantingche_004": [[184, 237, 4], [238, 296, 5], [297, 323, 4]],
    "kaobiantingche_005": [[169, 208, 4], [209, 254, 5], [255, 287, 4]],
    "kaobiantingche_006": [[130, 143, 4], [144, 195, 5], [196, 221, 4]],
    "tingzhi_001": [[26, 72, 6], [73, 210, 7], [211, 243, 6]],
    "tingzhi_002": [[105, 137, 6], [138, 288, 7], [289, 321, 6]],
    "tingzhi_003": [[44, 70, 6], [71, 279, 7], [280, 313, 6]],
    "tingzhi_004": [[13, 52, 6], [53, 197, 7], [198, 228, 6]],
    "tingzhi_005": [[97, 136, 6], [137, 260, 7], [261, 278, 6]],
    "youzhuanwan_001": [[171, 211, 8], [212, 270, 9], [271, 297, 8]],
    "youzhuanwan_002": [[290, 330, 8], [331, 402, 9], [403, 429, 8]],
    "youzhuanwan_003": [[59, 79, 8], [80, 145, 9], [146, 172, 8]],
    "youzhuanwan_004": [[150, 169, 8], [170, 241, 9], [242, 267, 8]],
    "youzhuanwan_005": [[125, 170, 8], [171, 236, 9], [237, 262, 8]],
    "youzhuanwan_006": [[65, 105, 8], [106, 177, 9], [178, 190, 8]],
    "zhixing_001": [[132, 192, 10], [193, 252, 11], [253, 285, 10]],
    "zhixing_002": [[570, 610, 10], [611, 663, 11], [664, 683, 10]],
    "zhixing_003": [[195, 234, 10], [235, 281, 11], [282, 306, 10]],
    "zhixing_004": [[250, 297, 10], [298, 343, 11], [344, 364, 10]],
    "zhixing_005": [[111, 157, 10], [158, 203, 11], [204, 230, 10]],
    "zhixing_006": [[92, 138, 10], [139, 190, 11], [191, 210, 10]],
    "zuozhuanwan_001": [[171, 197, 12], [198, 269, 13], [270, 296, 12]],
    "zuozhuanwan_002": [[500, 546, 12], [547, 638, 13], [639, 671, 12]],
    "zuozhuanwan_003": [[86, 112, 12], [113, 191, 13], [192, 218, 12]],
    "zuozhuanwan_004": [[178, 218, 12], [219, 290, 13], [291, 326, 12]],
    "zuozhuanwan_005": [[45, 91, 12], [92, 157, 13], [158, 192, 12]],
    "zuozhuanwandaizhuan_001": [[0, 112, 14], [113, 158, 15], [159, 191, 14]],
    "zuozhuanwandaizhuan_002": [[0, 19, 14], [20, 78, 15], [79, 109, 14]],
    "zuozhuanwandaizhuan_003": [[0, 65, 14], [66, 157, 15], [158, 177, 14]],
    "zuozhuanwandaizhuan_004": [[0, 112, 14], [113, 164, 15], [165, 194, 14]],
    "zuozhuanwandaizhuan_005": [[0, 38, 14], [39, 96, 15], [97, 130, 14]],
    "zuozhuanwandaizhuan_006": [[0, 85, 14], [86, 137, 15], [138, 165, 14]]
}

image_dir = "D:/v2e_project/v2e/processed_images"
label_dir = "D:/v2e_project/v2e/labels"
os.makedirs(label_dir, exist_ok=True)

# 获取所有图像文件名
image_files = [f for f in os.listdir(image_dir) if f.endswith(".jpg")]

# 遍历图像文件，加进度条
for image_file in tqdm(image_files, desc="生成标签文件"):
    try:
        name_part = image_file.replace(".jpg", "")
        gesture_name = "_".join(name_part.split("_")[:2])  # e.g., biandao_001
        frame_num = int(name_part.split("_")[-1])          # e.g., 070

        label = None
        for start, end, cls in gesture_ranges.get(gesture_name, []):
            if start <= frame_num <= end:
                label = cls
                break

        if label is not None:
            label_file = os.path.join(label_dir, name_part + ".txt")
            with open(label_file, "w") as f:
                f.write(f"{label} 0.5 0.5 1.0 1.0\n")  # 占位框中心和大小（可替换）
    except Exception as e:
        print(f"处理文件 {image_file} 出错：{e}")


