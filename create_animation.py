import cv2
import os
import glob
import re

# --- 配置参数 ---
RESULTS_DIR = r'D:\YY\python\MemSAM\result\CAMUS_full\vis\MemSAM'
VIDEO_OUTPUT_DIR = r'D:\YY\python\MemSAM\result\CAMUS_full\video\MemSAM' # <--- 这是你指定的新路径
PATIENT_ID = 'patient0456_4CH'  # <--- 在这里修改为你想要制作动画的视频ID
OUTPUT_FILE = f'{PATIENT_ID}_animation.mp4'
FRAME_RATE = 3  # 帧率 (每秒3帧)


# ----------------

def natural_sort_key(s):
    """用于自然排序 (e.g., 1, 2, ... 10) 而不是 (1, 10, 2)"""
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split(r'(\d+)', s)]


def create_video():
    # 1. 查找所有匹配的图像帧
    search_path = os.path.join(RESULTS_DIR, f"{PATIENT_ID}_*.png")
    # 排除包含 'area_plot' 的文件
    all_files = [f for f in glob.glob(search_path) if 'area_plot' not in f]

    if not all_files:
        print(f"错误：在 {RESULTS_DIR} 中没有找到 {PATIENT_ID} 的图像文件。")
        print("请确保：")
        print("1. test_video.py 已成功运行。")
        print(f"2. RESULTS_DIR 路径 ('{RESULTS_DIR}') 正确。")
        print(f"3. PATIENT_ID ('{PATIENT_ID}') 正确。")
        return

    # 2. 按帧编号进行自然排序
    all_files.sort(key=natural_sort_key)

    # 3. 读取第一张图以获取视频尺寸
    try:
        frame = cv2.imread(all_files[0])
        height, width, layers = frame.shape
    except Exception as e:
        print(f"读取第一张图像失败: {all_files[0]}, 错误: {e}")
        return

    # 4. 初始化视频写入器
    output_path = os.path.join(VIDEO_OUTPUT_DIR, OUTPUT_FILE)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # 使用 MP4 编码器
    video_writer = cv2.VideoWriter(output_path, fourcc, FRAME_RATE, (width, height))

    if not video_writer.isOpened():
        print(f"错误：无法创建视频文件于 {output_path}")
        return

    print(f"正在创建视频，共 {len(all_files)} 帧...")

    # 5. 循环读取图像并写入视频
    for image_file in all_files:
        frame = cv2.imread(image_file)
        if frame is not None:
            video_writer.write(frame)
        else:
            print(f"警告：跳过无法读取的帧 {image_file}")

    # 6. 释放资源
    video_writer.release()
    print(f"成功！动态动画已保存到: {output_path}")


if __name__ == "__main__":
    create_video()