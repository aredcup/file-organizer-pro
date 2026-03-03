#!/usr/bin/env python3
"""
一键文件整理大师 - 拯救你的混乱桌面

自动将杂乱文件夹中的文件按日期重命名，并按文件类型分类到子文件夹中。

使用方法：
    python file_organizer.py

或者直接运行：
    ./file_organizer.sh (Linux/macOS)
"""

import os
import shutil
import datetime


def organize_files(source_dir):
    """
    扫描源目录，按文件类型分类并按日期重命名。
    """
    if not os.path.exists(source_dir):
        print(f"错误：目录 {source_dir} 不存在")
        return

    # 定义文件分类映射
    categories = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx', '.ppt', '.xls'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        'Scripts': ['.py', '.js', '.html', '.css', '.json', '.ts'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
        'Audio': ['.mp3', '.wav', '.flac', '.aac']
    }

    print(f"开始整理目录: {source_dir}")
    print("=" * 50)

    moved_count = 0
    error_count = 0

    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)

        # 跳过目录和脚本自身
        if os.path.isdir(file_path) or filename == os.path.basename(__file__):
            continue

        # 获取文件扩展名
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # 确定目标分类
        target_category = 'Others'
        for category, extensions in categories.items():
            if ext in extensions:
                target_category = category
                break

        # 创建目标文件夹
        target_dir = os.path.join(source_dir, target_category)
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)

        # 生成新文件名 (原文件名_日期.扩展名)
        mod_time = os.path.getmtime(file_path)
        date_str = datetime.datetime.fromtimestamp(mod_time).strftime('%Y%m%d')
        new_filename = f"{os.path.splitext(filename)[0]}_{date_str}{ext}"
        new_file_path = os.path.join(target_dir, new_filename)

        # 移动文件
        try:
            shutil.move(file_path, new_file_path)
            print(f"✓ 已移动: {filename} -> {target_category}/{new_filename}")
            moved_count += 1
        except Exception as e:
            print(f"✗ 移动失败 {filename}: {e}")
            error_count += 1

    print("=" * 50)
    print(f"整理完成！成功移动 {moved_count} 个文件，失败 {error_count} 个。")


def main():
    """主函数"""
    # 用户输入目录，此处为演示默认使用当前目录
    target_folder = input("请输入需要整理的文件夹路径 (按回车使用当前目录): ").strip()
    if not target_folder:
        target_folder = os.getcwd()

    print("\n" + "=" * 50)
    print("一键文件整理大师")
    print("=" * 50)
    print(f"目标目录: {target_folder}")
    print("注意：本工具仅在本地运行，不会上传任何数据，安全隐私。")
    print("=" * 50 + "\n")

    confirm = input("确认开始整理？(y/n): ").strip().lower()
    if confirm == 'y':
        organize_files(target_folder)
    else:
        print("已取消。")


if __name__ == "__main__":
    main()
