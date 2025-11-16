# 🚀 Windows 11 快速开始指南

## 5 分钟快速上手

### 步骤 1：安装 Python（如果尚未安装）

1. 访问 https://www.python.org/downloads/
2. 下载最新的 Python 3.x 版本
3. **重要**：安装时勾选 "Add Python to PATH"
4. 点击 "Install Now"

### 步骤 2：下载项目

解压项目到任意文件夹，例如：
```
C:\TwitterAutoComment
```

### 步骤 3：一键安装

**双击运行 `setup.bat`**

这会自动：
- ✓ 创建虚拟环境
- ✓ 安装所有依赖
- ✓ 创建配置文件

### 步骤 4：配置

用记事本打开 `config.json`，填写以下信息：

```json
{
  "tweet_url": "要评论的推文链接",
  "image_path": "data/你的图片.jpg",
  "twitter_credentials": {
    "username": "你的推特用户名",
    "password": "你的推特密码"
  }
}
```

### 步骤 5：准备图片

把要评论的图片放到 `data` 文件夹里

### 步骤 6：运行

**双击运行 `run.bat`**

## 📝 配置示例

### 每小时自动评论一次

```json
{
  "tweet_url": "https://twitter.com/elonmusk/status/1234567890",
  "image_path": "data/my_image.png",
  "comment_text": "",
  "schedule_type": "hourly",
  "schedule_interval": 1,
  "twitter_credentials": {
    "username": "your_username",
    "password": "your_password"
  }
}
```

### 每 5 分钟自动评论一次

```json
{
  "tweet_url": "https://twitter.com/elonmusk/status/1234567890",
  "image_path": "data/my_image.png",
  "schedule_type": "minute",
  "schedule_interval": 5,
  "twitter_credentials": {
    "username": "your_username",
    "password": "your_password"
  }
}
```

## ❓ 常见问题

### 问题：找不到 Python

**解决**：重新安装 Python，确保勾选 "Add Python to PATH"

### 问题：登录失败

**解决**：
- 检查用户名和密码
- 关闭 Twitter 二次验证
- 使用邮箱登录而非用户名

### 问题：找不到推文

**解决**：
- 检查推文链接是否正确
- 确保网络连接正常
- 在 config.json 中增加 `"wait_timeout": 60`

### 问题：图片上传失败

**解决**：
- 确保图片在 data 文件夹中
- 检查图片格式（支持 JPG/PNG/GIF）
- 确保图片小于 5MB

## 📂 文件说明

| 文件 | 说明 |
|------|------|
| `setup.bat` | 一键安装脚本 |
| `run.bat` | 启动程序脚本 |
| `config.json` | 配置文件（需要您填写） |
| `data/` | 存放图片的文件夹 |
| `logs/` | 日志文件夹 |

## 🛑 如何停止程序

在运行窗口中按 `Ctrl + C`

## 📞 需要帮助？

详细文档：`README_CN.md`

## ⚠️ 使用提示

- 建议使用测试账号
- 不要设置过于频繁的间隔（推荐至少 1 小时）
- 请遵守 Twitter 使用条款

---

**开始使用吧！** 🎉
