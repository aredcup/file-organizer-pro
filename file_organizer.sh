#!/bin/bash
# 一键文件整理大师 - Shell 包装器
# 用于在 Linux/macOS 系统上直接运行 Python 脚本

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="$SCRIPT_DIR/file_organizer.py"

if [ ! -f "$PYTHON_SCRIPT" ]; then
    echo "错误：找不到 file_organizer.py"
    exit 1
fi

# 检查 Python3 是否可用
if ! command -v python3 &> /dev/null; then
    echo "错误：需要 Python 3 才能运行此工具"
    echo "请安装 Python 3：sudo apt-get install python3"
    exit 1
fi

echo "========================================"
echo "一键文件整理大师"
echo "========================================"
echo "注意：本工具仅在本地运行，不会上传任何数据，安全隐私。"
echo "========================================"
echo ""

# 运行 Python 脚本
python3 "$PYTHON_SCRIPT"
