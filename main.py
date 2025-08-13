import os
import shutil
import filetype  # 需要安装filetype库
import argparse

def detect_file_type(file_path):
    """使用filetype库检测文件类型"""
    try:
        # 使用filetype库检测文件类型
        kind = filetype.guess(file_path)
        if kind:
            return kind.mime
        else:
            return None
    except Exception as e:
        print(f"检测文件类型出错: {e}")
        return None

def get_extension_from_mime(mime_type):
    """根据MIME类型获取对应的文件扩展名"""
    mime_to_ext = {
        'image/jpeg': '.jpg',
        'image/png': '.png',
        'image/gif': '.gif',
        'image/bmp': '.bmp',
        'text/plain': '.txt',
        'text/html': '.html',
        'application/pdf': '.pdf',
        'application/msword': '.doc',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx',
        'application/vnd.ms-excel': '.xls',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': '.xlsx',
        'application/vnd.ms-powerpoint': '.ppt',
        'application/vnd.openxmlformats-officedocument.presentationml.presentation': '.pptx',
        'application/zip': '.zip',
        'application/gzip': '.gz',
        'application/x-tar': '.tar',
        'audio/mpeg': '.mp3',
        'video/mp4': '.mp4',
        'video/x-matroska': '.mkv',
        # 可以根据需要添加更多MIME类型和扩展名的映射
    }
    return mime_to_ext.get(mime_type, '.unknown')

def process_directory(input_dir):
    """处理输入目录中的无扩展名文件"""
    # 创建输出目录
    output_dir = os.path.join(input_dir, 'processed_files')
    os.makedirs(output_dir, exist_ok=True)

    # 遍历输入目录中的所有文件
    for filename in os.listdir(input_dir):
        file_path = os.path.join(input_dir, filename)

        # 跳过目录
        if os.path.isdir(file_path):
            continue

        # 检查文件是否没有扩展名
        if '.' not in filename:
            print(f"找到无扩展名文件: {filename}")

            # 检测文件类型
            mime_type = detect_file_type(file_path)
            if mime_type:
                print(f"  文件类型: {mime_type}")

                # 获取扩展名
                extension = get_extension_from_mime(mime_type)
                new_filename = f"{filename}{extension}"
                new_file_path = os.path.join(output_dir, new_filename)

                # 复制并重命名文件
                shutil.copy2(file_path, new_file_path)
                print(f"  已复制并重命名为: {new_filename}")
            else:
                print(f"  无法检测文件类型，跳过该文件")

if __name__ == "__main__":
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description='检测并修复无扩展名文件')
    parser.add_argument('input_dir', help='要处理的目录路径')
    args = parser.parse_args()

    # 检查输入目录是否存在
    if not os.path.isdir(args.input_dir):
        print(f"错误: 目录 '{args.input_dir}' 不存在")
        exit(1)

    # 处理目录
    process_directory(args.input_dir)
    print("处理完成!")