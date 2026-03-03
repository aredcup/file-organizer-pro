# 一键文件整理大师 (File Organizer Pro)

> 拯救你的混乱桌面 - 自动分类、重命名、整理文件

## 🌟 功能特性

- **智能分类**：自动将图片、文档、脚本、视频等归档到对应文件夹
- **日期标记**：给文件加上修改日期后缀，方便版本管理
- **一键运行**：无需安装复杂环境，双击即可运行
- **隐私安全**：仅在本地运行，不会上传任何数据

## 📦 快速开始

### 方式 1：直接运行 Python 脚本

```bash
# 1. 确保已安装 Python 3.6+
python --version

# 2. 下载 file_organizer.py

# 3. 运行
python file_organizer.py
```

### 方式 2：使用 Shell 包装器（Linux/macOS）

```bash
chmod +x file_organizer.sh
./file_organizer.sh
```

## 💡 使用示例

```
请输入需要整理的文件夹路径 (按回车使用当前目录): /home/user/Downloads
确认开始整理？(y/n): y

==================================================
开始整理目录: /home/user/Downloads
==================================================
✓ 已移动: screenshot.png -> Images/screenshot_20260303.png
✓ 已移动: report.pdf -> Documents/report_20260303.pdf
✓ 已移动: script.py -> Scripts/script_20260303.py
==================================================
整理完成！成功移动 3 个文件，失败 0 个。
```

## 📁 支持的文件类型

| 分类 | 支持的扩展名 |
|------|-------------|
| Images | .jpg, .jpeg, .png, .gif, .bmp, .webp |
| Documents | .pdf, .doc, .docx, .txt, .xlsx, .pptx, .ppt, .xls |
| Archives | .zip, .rar, .7z, .tar, .gz |
| Scripts | .py, .js, .html, .css, .json, .ts |
| Videos | .mp4, .avi, .mkv, .mov, .wmv |
| Audio | .mp3, .wav, .flac, .aac |

## 🔒 隐私承诺

- ✅ 仅在本地运行，无网络请求
- ✅ 不收集任何用户数据
- ✅ 开源透明，代码可审计
- ✅ 无恶意代码，安全可靠

## 🎯 适用场景

- 整理下载文件夹
- 清理桌面杂乱文件
- 归档项目文档
- 管理媒体文件

## 💬 反馈与支持

如有问题或建议，欢迎通过以下方式联系：
- GitHub Issues
- Email: support@example.com

## 📄 许可证

MIT License - 自由使用、修改、分发

---

**让文件整理变得简单！** 🚀
