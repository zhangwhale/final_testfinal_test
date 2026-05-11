import itertools

# 处理动作序列：去除重复部分并返回简化的序列
def process_sequence(sequence):
    # 去除序列中的重复元素，保留首次出现的元素
    unique_sequence = []
    for num in sequence:
        if not unique_sequence or unique_sequence[-1] != num:
            unique_sequence.append(num)

    # 转换回字符串形式
    simplified_sequence = ''.join(map(str, unique_sequence))

    # 假设我们只关心每个不同的手势命令，例如biandao为0，tingzhi为1等
    # 你可以根据简化后的序列来确认手势命令
    return simplified_sequence

# 示例：推理过程中检测到的动作序列
detected_sequence = [0, 0, 0, 0, 0, 1, 6, 1, 6, 1, 6, 1, 1, 1, 1, 6, 1, 6, 1, 6, 1, 1, 1, 0, 0, 0, 0]

# 使用 process_sequence 函数去重并简化序列
simplified_sequence = process_sequence(detected_sequence)

# 输出简化后的序列
print(f"Simplified sequence: {simplified_sequence}")

# 判断是否完成命令
if simplified_sequence == '01':  # 比如 '01'表示biandao手势
    print("Detected biandao command.")
elif simplified_sequence == '16':  # 比如 '16'表示空白图像（空白图像会被过滤掉）
    print("Blank image detected, ignoring.")
else:
    print("Detected other command.")
