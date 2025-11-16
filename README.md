# Twitter 自动评论系统

一个功能强大的 Python 应用程序，可以自动在指定的推文下发送带图片的评论，支持定时执行。

## 功能特点

- ✅ 支持指定推文 URL，自动发送评论
- ✅ 支持上传图片作为评论内容
- ✅ 灵活的定时执行：每分钟、每小时或每天
- ✅ 双模式支持：Selenium 网页自动化 / Twitter API
- ✅ 完整的日志记录系统
- ✅ 支持多种浏览器：Chrome、Firefox、Edge
- ✅ 可在 Windows 11 上直接运行

## 系统要求

- Windows 11（或其他操作系统）
- Python 3.8 或更高版本
- Chrome/Firefox/Edge 浏览器（使用 Selenium 模式时）

## 快速开始

### 1. 安装 Python

从 [Python 官网](https://www.python.org/downloads/) 下载并安装 Python 3.8+。

安装时请勾选 "Add Python to PATH" 选项。

### 2. 下载项目

将项目文件下载到本地目录，例如：`C:\TwitterAutoComment`

### 3. 安装依赖

打开命令提示符（CMD）或 PowerShell，进入项目目录：

```bash
cd C:\TwitterAutoComment
```

安装所需的 Python 库：

```bash
pip install -r requirements.txt
```

### 4. 配置系统

复制配置示例文件：

```bash
copy config.example.json config.json
```

编辑 `config.json` 文件，填入您的信息：

```json
{
  "tweet_url": "https://twitter.com/username/status/1234567890123456789",
  "image_path": "data/comment_image.jpg",
  "comment_text": "可选的评论文字",
  
  "schedule_type": "hourly",
  "schedule_interval": 1,
  "run_immediately": true,
  
  "automation_method": "selenium",
  "browser": "chrome",
  "headless": false,
  "wait_timeout": 30,
  
  "twitter_credentials": {
    "username": "your_twitter_username",
    "password": "your_twitter_password"
  }
}
```

### 5. 准备图片

将要评论的图片放在 `data` 目录下，例如：`data/comment_image.jpg`

确保 `config.json` 中的 `image_path` 指向该图片。

### 6. 运行程序

```bash
python main.py
```

程序将按照配置的时间间隔自动执行评论任务。

按 `Ctrl+C` 停止程序。

## 配置说明

### 基本配置

| 配置项 | 说明 | 示例 |
|--------|------|------|
| `tweet_url` | 要评论的推文 URL | `https://twitter.com/user/status/123...` |
| `image_path` | 图片文件路径 | `data/comment_image.jpg` |
| `comment_text` | 评论文字（可选） | `"这是评论文字"` |

### 定时配置

| 配置项 | 说明 | 可选值 |
|--------|------|--------|
| `schedule_type` | 定时类型 | `minute`（分钟）、`hourly`（小时）、`daily`（天） |
| `schedule_interval` | 间隔数量 | 正整数，如 `1`、`5`、`24` |
| `run_immediately` | 启动时立即运行一次 | `true` 或 `false` |

### 自动化方式

| 配置项 | 说明 | 可选值 |
|--------|------|--------|
| `automation_method` | 自动化方式 | `selenium`（推荐）或 `api` |
| `browser` | 浏览器类型（仅 Selenium） | `chrome`、`firefox`、`edge` |
| `headless` | 无头模式（不显示浏览器窗口） | `true` 或 `false` |
| `wait_timeout` | 元素等待超时时间（秒） | `30` |

### Twitter 凭证

#### Selenium 模式（推荐）

```json
"twitter_credentials": {
  "username": "你的推特用户名或邮箱",
  "password": "你的推特密码"
}
```

#### API 模式（需要开发者账号）

```json
"twitter_credentials": {
  "api_key": "你的 API Key",
  "api_secret": "你的 API Secret",
  "access_token": "你的 Access Token",
  "access_token_secret": "你的 Access Token Secret"
}
```

## 使用示例

### 示例 1：每小时自动评论

```json
{
  "tweet_url": "https://twitter.com/elonmusk/status/1234567890",
  "image_path": "data/my_image.png",
  "schedule_type": "hourly",
  "schedule_interval": 1
}
```

### 示例 2：每 5 分钟自动评论

```json
{
  "tweet_url": "https://twitter.com/elonmusk/status/1234567890",
  "image_path": "data/my_image.png",
  "schedule_type": "minute",
  "schedule_interval": 5
}
```

### 示例 3：每天自动评论（无头模式）

```json
{
  "tweet_url": "https://twitter.com/elonmusk/status/1234567890",
  "image_path": "data/my_image.png",
  "schedule_type": "daily",
  "schedule_interval": 1,
  "headless": true
}
```

## 日志文件

程序运行时会在 `logs` 目录下生成日志文件：

- 文件名格式：`twitter_auto_comment_YYYYMMDD.log`
- 记录所有操作和错误信息
- 可用于故障排查

## 打包为 EXE 文件（可选）

如果您想将程序打包为独立的 `.exe` 文件：

### 安装 PyInstaller

```bash
pip install pyinstaller
```

### 打包程序

```bash
pyinstaller --onefile --name TwitterAutoComment --add-data "src;src" main.py
```

打包完成后，在 `dist` 目录下会生成 `TwitterAutoComment.exe` 文件。

将以下文件复制到同一目录：
- `config.json`
- `data` 目录（包含图片）

然后双击 `TwitterAutoComment.exe` 运行。

## 注意事项

### 1. 浏览器驱动

使用 Selenium 模式时，程序会自动下载并管理浏览器驱动（通过 webdriver-manager）。

首次运行时可能需要下载驱动，请确保网络连接正常。

### 2. Twitter 账号安全

- 建议使用测试账号
- 不要设置过于频繁的评论间隔（可能触发 Twitter 限制）
- 妥善保管 `config.json` 文件，不要泄露密码

### 3. 反自动化检测

Twitter 可能会检测自动化行为，建议：
- 不要使用无头模式（`headless: false`）
- 设置合理的评论间隔（建议至少 1 小时）
- 评论内容多样化

### 4. API 模式限制

使用 Twitter API 需要：
- 申请 Twitter 开发者账号
- 创建应用并获取 API 凭证
- 注意 API 调用限制

## 故障排查

### 问题 1：找不到浏览器驱动

**解决方法**：确保已安装对应的浏览器（Chrome/Firefox/Edge），webdriver-manager 会自动下载驱动。

### 问题 2：登录失败

**解决方法**：
- 检查用户名和密码是否正确
- 检查是否需要二次验证（建议关闭二次验证）
- 尝试手动登录一次 Twitter 网页版

### 问题 3：找不到推文元素

**解决方法**：
- 增加 `wait_timeout` 值（如 `60`）
- 检查推文 URL 是否正确
- 检查网络连接

### 问题 4：图片上传失败

**解决方法**：
- 确保图片路径正确
- 确保图片格式支持（JPG、PNG、GIF）
- 确保图片大小不超过 5MB

## 项目结构

```
TwitterAutoComment/
├── main.py                 # 主程序入口
├── config.json            # 配置文件（需手动创建）
├── config.example.json    # 配置文件示例
├── requirements.txt       # Python 依赖
├── README.md             # 本文档
├── src/                  # 源代码目录
│   ├── __init__.py
│   ├── config_loader.py       # 配置加载模块
│   ├── logger_setup.py        # 日志配置模块
│   ├── twitter_api_client.py  # Twitter API 客户端
│   ├── twitter_selenium_client.py  # Selenium 客户端
│   ├── comment_executor.py    # 评论执行模块
│   └── scheduler.py          # 定时调度模块
├── data/                 # 数据目录（存放图片）
│   └── comment_image.jpg
└── logs/                 # 日志目录（自动生成）
    └── twitter_auto_comment_YYYYMMDD.log
```

## 技术栈

- **Python 3.8+**
- **Selenium**：网页自动化
- **Tweepy**：Twitter API 客户端
- **APScheduler**：任务调度
- **webdriver-manager**：自动管理浏览器驱动

## 许可证

本项目仅供学习和研究使用。

使用本程序时，请遵守 Twitter 服务条款和相关法律法规。

## 免责声明

本工具仅用于学习和研究目的。使用者应遵守 Twitter 的使用条款和政策。作者不对使用本工具造成的任何后果负责，包括但不限于账号被封禁、法律问题等。

请合理使用自动化工具，尊重平台规则和其他用户。

## 支持与反馈

如有问题或建议，欢迎提交 Issue。

---

**祝使用愉快！** 🎉
