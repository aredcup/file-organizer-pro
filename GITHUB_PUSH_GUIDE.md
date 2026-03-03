# GitHub 推送指南

## 📋 当前状态

✅ Git 仓库已初始化
✅ 所有文件已提交（16 files, 1673+ insertions）
✅ 远程仓库已配置：`git@github.com:aredcup/file-organizer-pro.git`
⚠️ SSH 密钥未配置，无法自动推送

## 🔧 解决方案（3 种方式）

### 方式 1：使用 HTTPS 推送（推荐）

```bash
cd /home/ubuntu/.picoclaw/workspace/projects/money-strategy-agent

# 删除 SSH 远程仓库
git remote remove origin

# 添加 HTTPS 远程仓库
git remote add origin https://github.com/aredcup/file-organizer-pro.git

# 推送代码（会提示输入 GitHub 用户名和 Personal Access Token）
git push -u origin main
```

**需要 GitHub Personal Access Token：**
1. 访问：https://github.com/settings/tokens
2. 点击 "Generate new token" → "Generate new token (classic)"
3. 勾选权限：`repo`（完整仓库访问权限）
4. 生成 token（只显示一次，请保存）
5. 推送时：
   - Username: `aredcup`
   - Password: `你的 Personal Access Token`

---

### 方式 2：配置 SSH 密钥（长期推荐）

```bash
# 1. 生成 SSH 密钥
ssh-keygen -t ed25519 -C "aredcup@github.com"

# 2. 启动 SSH agent
eval "$(ssh-agent -s)"

# 3. 添加密钥到 agent
ssh-add ~/.ssh/id_ed25519

# 4. 查看公钥
cat ~/.ssh/id_ed25519.pub
```

**添加公钥到 GitHub：**
1. 复制上面输出的公钥（以 `ssh-ed25519` 开头）
2. 访问：https://github.com/settings/keys
3. 点击 "New SSH key"
4. 粘贴公钥，保存

**推送代码：**
```bash
cd /home/ubuntu/.picoclaw/workspace/projects/money-strategy-agent
git push -u origin main
```

---

### 方式 3：在本地 Windows 推送（如果你有本地环境）

```bash
# 在你的本地 Windows 机器上
git clone https://github.com/aredcup/file-organizer-pro.git
cd file-organizer-pro

# 复制所有项目文件到这个目录
# 然后提交并推送
git add .
git commit -m "Initial commit: File Organizer Pro"
git push -u origin main
```

---

## 📦 推送后的文件结构

```
file-organizer-pro/
├── file_organizer.py           # 基础版
├── file_organizer_pro.py       # 专业版
├── file_organizer.sh            # Shell 包装器
├── README.md                    # 使用说明
├── LICENSE                      # MIT License
├── CONTRIBUTING.md              # 贡献指南
├── .gitignore                   # Git 忽略规则
├── setup.py                     # 安装配置
├── sales_tracker.json           # 销售追踪
├── promotion_report.json        # 推广报告
├── OPTIMIZATION_PLAN.md         # 优化计划
├── FINAL_REPORT.md              # 最终报告
└── AUTONOMOUS_EXECUTION_SUMMARY.md  # 执行总结
```

---

## ✅ 推送成功后的下一步

1. **验证仓库**
   - 访问：https://github.com/aredcup/file-organizer-pro
   - 确认所有文件已上传

2. **创建 GitHub Release**
   - 在 GitHub 仓库页面点击 "Releases"
   - 点击 "Create a new release"
   - Tag: `v1.0.0`
   - Title: `File Organizer Pro v1.0.0`
   - Description: 复制 README.md 内容
   - 点击 "Publish release"

3. **配置 Gumroad**
   - 注册：https://gumroad.com/signup
   - 创建产品，上传文件
   - 设置价格（建议 $5-$15）

4. **开始推广**
   - 发布 Reddit 帖子
   - 分享到相关社区

---

## 🚨 注意事项

- ⚠️ Personal Access Token 只显示一次，请妥善保存
- ⚠️ 不要在公开场合分享你的 token
- ✅ 推送成功后，仓库地址将是：https://github.com/aredcup/file-organizer-pro

---

**推荐使用方式 1（HTTPS），最快最简单。**
