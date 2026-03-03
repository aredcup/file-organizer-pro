#!/usr/bin/env python3
"""
File Organizer Pro - 专业版

功能特性：
- 批量处理多个文件夹
- 自定义文件分类规则
- 撤销操作
- 操作日志记录
- 配置文件支持
"""

import os
import shutil
import json
import datetime
from pathlib import Path
from typing import Dict, List, Optional


class FileOrganizerPro:
    """文件整理专业版"""

    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.config = self.load_config()
        self.history = []
        self.history_file = "history.log"

    def load_config(self) -> Dict:
        """加载配置文件"""
        default_config = {
            "categories": {
                'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'],
                'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx', '.ppt', '.xls'],
                'Archives': ['.zip', '.rar', '.7', '.tar', '.gz'],
                'Scripts': ['.py', '.js', '.html', '.css', '.json', '.ts'],
                'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
                'Audio': ['.mp3', '.wav', '.flac', '.aac']
            },
            "add_date_suffix": True,
            "create_backup": False,
            "verbose": True
        }

        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"⚠️  配置文件加载失败，使用默认配置: {e}")
                return default_config
        else:
            self.save_config(default_config)
            return default_config

    def save_config(self, config: Dict):
        """保存配置文件"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)

    def log_action(self, action: str, details: Dict):
        """记录操作日志"""
        log_entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "action": action,
            "details": details
        }
        self.history.append(log_entry)

        # 保存到文件
        with open(self.history_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')

    def organize_files(self, source_dir: str) -> Dict:
        """整理文件"""
        if not os.path.exists(source_dir):
            return {"success": False, "error": f"目录不存在: {source_dir}"}

        result = {
            "success": True,
            "source_dir": source_dir,
            "moved_files": [],
            "errors": []
        }

        for filename in os.listdir(source_dir):
            file_path = os.path.join(source_dir, filename)

            # 跳过目录
            if os.path.isdir(file_path):
                continue

            # 获取文件扩展名
            _, ext = os.path.splitext(filename)
            ext = ext.lower()

            # 确定目标分类
            target_category = 'Others'
            for category, extensions in self.config["categories"].items():
                if ext in extensions:
                    target_category = category
                    break

            # 创建目标文件夹
            target_dir = os.path.join(source_dir, target_category)
            if not os.path.exists(target_dir):
                os.makedirs(target_dir)

            # 生成新文件名
            new_filename = filename
            if self.config["add_date_suffix"]:
                mod_time = os.path.getmtime(file_path)
                date_str = datetime.datetime.fromtimestamp(mod_time).strftime('%Y%m%d')
                new_filename = f"{os.path.splitext(filename)[0]}_{date_str}{ext}"

            new_file_path = os.path.join(target_dir, new_filename)

            # 移动文件
            try:
                shutil.move(file_path, new_file_path)
                result["moved_files"].append({
                    "from": file_path,
                    "to": new_file_path,
                    "category": target_category
                })

                if self.config["verbose"]:
                    print(f"✓ 已移动: {filename} -> {target_category}/{new_filename}")

            except Exception as e:
                error_msg = f"移动失败 {filename}: {e}"
                result["errors"].append(error_msg)
                if self.config["verbose"]:
                    print(f"✗ {error_msg}")

        # 记录操作
        self.log_action("organize", result)

        return result

    def organize_batch(self, directories: List[str]) -> List[Dict]:
        """批量整理多个文件夹"""
        results = []
        for directory in directories:
            print(f"\n处理目录: {directory}")
            result = self.organize_files(directory)
            results.append(result)
        return results

    def undo_last_operation(self) -> Dict:
        """撤销最后一次操作"""
        if not self.history:
            return {"success": False, "error": "没有可撤销的操作"}

        last_operation = self.history[-1]

        if last_operation["action"] != "organize":
            return {"success": False, "error": "只能撤销整理操作"}

        result = {
            "success": True,
            "undone_files": [],
            "errors": []
        }

        for move in last_operation["details"]["moved_files"]:
            try:
                shutil.move(move["to"], move["from"])
                result["undone_files"].append(move)
                print(f"✓ 已撤销: {move['to']} -> {move['from']}")
            except Exception as e:
                error_msg = f"撤销失败 {move['to']}: {e}"
                result["errors"].append(error_msg)
                print(f"✗ {error_msg}")

        # 记录撤销操作
        self.log_action("undo", result)

        return result

    def add_custom_rule(self, category: str, extensions: List[str]):
        """添加自定义分类规则"""
        if category not in self.config["categories"]:
            self.config["categories"][category] = []

        for ext in extensions:
            if not ext.startswith('.'):
                ext = '.' + ext
            if ext not in self.config["categories"][category]:
                self.config["categories"][category].append(ext)

        self.save_config(self.config)
        print(f"✓ 已添加规则: {category} -> {extensions}")

    def show_stats(self):
        """显示统计信息"""
        print("\n" + "=" * 50)
        print("📊 统计信息")
        print("=" * 50)

        total_operations = len(self.history)
        organize_operations = sum(1 for h in self.history if h["action"] == "organize")
        undo_operations = sum(1 for h in self.history if h["action"] == "undo")

        print(f"总操作数: {total_operations}")
        print(f"整理操作: {organize_operations}")
        print(f"撤销操作: {undo_operations}")

        if organize_operations > 0:
            total_moved = sum(
                len(h["details"]["moved_files"])
                for h in self.history
                if h["action"] == "organize"
            )
            print(f"已整理文件: {total_moved}")


def main():
    """主函数"""
    print("=" * 50)
    print("File Organizer Pro - 专业版")
    print("=" * 50)

    # 创建整理器实例
    organizer = FileOrganizerPro()

    while True:
        print("\n请选择操作:")
        print("1. 整理单个文件夹")
        print("2. 批量整理多个文件夹")
        print("3. 撤销最后一次操作")
        print("4. 添加自定义规则")
        print("5. 查看统计信息")
        print("6. 退出")

        choice = input("\n请输入选项 (1-6): ").strip()

        if choice == "1":
            target_folder = input("请输入文件夹路径: ").strip()
            if target_folder:
                result = organizer.organize_files(target_folder)
                print(f"\n✅ 整理完成！移动了 {len(result['moved_files'])} 个文件")

        elif choice == "2":
            dirs_input = input("请输入文件夹路径（多个路径用逗号分隔）: ").strip()
            directories = [d.strip() for d in dirs_input.split(',') if d.strip()]
            if directories:
                results = organizer.organize_batch(directories)
                total_moved = sum(len(r['moved_files']) for r in results)
                print(f"\n✅ 批量整理完成！共移动了 {total_moved} 个文件")

        elif choice == "3":
            result = organizer.undo_last_operation()
            if result["success"]:
                print(f"\n✅ 撤销完成！恢复了 {len(result['undone_files'])} 个文件")
            else:
                print(f"\n❌ {result['error']}")

        elif choice == "4":
            category = input("请输入分类名称: ").strip()
            extensions = input("请输入文件扩展名（多个用空格分隔）: ").strip().split()
            if category and extensions:
                organizer.add_custom_rule(category, extensions)

        elif choice == "5":
            organizer.show_stats()

        elif choice == "6":
            print("\n👋 再见！")
            break

        else:
            print("\n❌ 无效选项，请重新输入")


if __name__ == "__main__":
    main()
