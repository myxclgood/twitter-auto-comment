# 故障排查指南

## 目录

1. [安装问题](#安装问题)
2. [配置问题](#配置问题)
3. [登录问题](#登录问题)
4. [浏览器问题](#浏览器问题)
5. [执行问题](#执行问题)
6. [网络问题](#网络问题)

---

## 安装问题

### 错误：找不到 Python 命令

**症状：**
```
'python' 不是内部或外部命令，也不是可运行的程序或批处理文件。
```

**原因：** Python 未安装或未添加到系统 PATH

**解决方法：**

1. **检查 Python 是否安装：**
   - 打开开始菜单，搜索 "Python"
   - 如果没有找到，需要安装 Python

2. **重新安装 Python：**
   - 从 https://www.python.org/downloads/ 下载
   - 安装时**务必勾选** "Add Python to PATH"
   - 完成安装后重启电脑

3. **手动添加到 PATH（高级）：**
   - 右键"此电脑" → "属性"
   - "高级系统设置" → "环境变量"
   - 在系统变量中找到 Path，添加 Python 安装路径

### 错误：pip install 失败

**症状：**
```
ERROR: Could not install packages due to an EnvironmentError
```

**解决方法：**

1. **升级 pip：**
   ```bash
   python -m pip install --upgrade pip
   ```

2. **使用国内镜像源：**
   ```bash
   pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
   ```

3. **以管理员身份运行：**
   - 右键命令提示符 → "以管理员身份运行"

---

## 配置问题

### 错误：config.json not found

**症状：**
```
Configuration file not found: config.json
```

**解决方法：**

1. 确认 config.json 文件存在于项目根目录
2. 如果不存在，复制示例文件：
   ```bash
   copy config.example.json config.json
   ```
3. 编辑 config.json 填写您的信息

### 错误：JSON 格式错误

**症状：**
```
json.decoder.JSONDecodeError: Expecting ',' delimiter
```

**原因：** config.json 格式不正确

**解决方法：**

1. 检查 JSON 语法：
   - 所有字符串用双引号 `"`
   - 键值对用逗号 `,` 分隔
   - 最后一项后面不要有逗号
   - 括号要配对

2. 使用在线 JSON 验证工具：
   - https://jsonlint.com/

3. 正确的格式示例：
   ```json
   {
     "tweet_url": "https://...",
     "image_path": "data/image.jpg",
     "twitter_credentials": {
       "username": "user",
       "password": "pass"
     }
   }
   ```

### 错误：Image file not found

**症状：**
```
Image file not found: data/comment_image.jpg
```

**解决方法：**

1. 确认图片文件存在于指定路径
2. 检查路径是否正确（区分大小写）
3. 使用正斜杠 `/` 或双反斜杠 `\\`：
   - 正确：`data/image.jpg`
   - 正确：`data\\image.jpg`
   - 错误：`data\image.jpg`

---

## 登录问题

### 错误：Login failed - elements not found

**症状：**
```
Login timeout - elements not found
```

**可能原因：**
1. 网络延迟导致页面加载慢
2. Twitter 页面结构变化
3. 被 Twitter 识别为机器人

**解决方法：**

1. **增加超时时间：**
   ```json
   "wait_timeout": 60
   ```

2. **关闭无头模式以便观察：**
   ```json
   "headless": false
   ```

3. **检查网络连接：**
   - 确保能正常访问 Twitter

4. **更新 Selenium：**
   ```bash
   pip install --upgrade selenium
   ```

### 错误：Twitter 要求额外验证

**症状：**
```
Twitter is asking for additional verification (phone/email)
```

**原因：** Twitter 检测到不寻常的登录活动

**解决方法：**

1. **手动登录一次：**
   - 在浏览器中手动登录 Twitter
   - 完成所有验证步骤
   - 然后再运行程序

2. **使用专用测试账号：**
   - 创建新的 Twitter 账号用于测试
   - 正常使用几天后再用于自动化

3. **关闭二次验证：**
   - 进入 Twitter 设置
   - 关闭两步验证

### 错误：密码错误

**症状：**
登录界面停留在密码输入页面

**解决方法：**

1. 确认 config.json 中的密码正确
2. 尝试手动登录验证密码
3. 如果密码包含特殊字符，确保 JSON 转义正确：
   - `"` → `\"`
   - `\` → `\\`

---

## 浏览器问题

### 错误：WebDriver 初始化失败

**症状：**
```
Failed to initialize WebDriver
```

**解决方法：**

1. **确认浏览器已安装：**
   - Chrome: https://www.google.com/chrome/
   - Firefox: https://www.mozilla.org/firefox/
   - Edge: Windows 11 自带

2. **更新浏览器到最新版本**

3. **清理旧的驱动：**
   ```bash
   pip uninstall webdriver-manager
   pip install webdriver-manager
   ```

4. **尝试不同的浏览器：**
   ```json
   "browser": "edge"
   ```

### 错误：chromedriver 版本不匹配

**症状：**
```
This version of ChromeDriver only supports Chrome version XX
```

**解决方法：**

1. **更新 Chrome 浏览器**

2. **让 webdriver-manager 自动处理：**
   - webdriver-manager 会自动下载匹配版本

3. **如果问题持续，清理缓存：**
   ```bash
   # 删除 C:\Users\你的用户名\.wdm 文件夹
   ```

---

## 执行问题

### 错误：找不到推文

**症状：**
```
Timeout while loading tweet
```

**解决方法：**

1. **确认推文 URL 正确：**
   - 格式：`https://twitter.com/username/status/1234567890`
   - 或：`https://x.com/username/status/1234567890`

2. **确认推文存在且公开：**
   - 在浏览器中打开链接验证

3. **增加等待时间：**
   ```json
   "wait_timeout": 60
   ```

### 错误：找不到回复按钮

**症状：**
```
Timeout while locating reply button
```

**解决方法：**

1. **确保已登录成功**
2. **检查账号是否被限制回复**
3. **关闭无头模式查看实际情况：**
   ```json
   "headless": false
   ```

### 错误：图片上传失败

**症状：**
```
Failed to upload image
```

**解决方法：**

1. **检查图片格式：**
   - 支持：JPG, PNG, GIF
   - 不支持：BMP, TIFF, WebP

2. **检查图片大小：**
   - 推荐：< 5MB
   - 如果过大，使用图片压缩工具

3. **使用绝对路径：**
   ```json
   "image_path": "C:/TwitterAutoComment/data/image.jpg"
   ```

### 错误：发送评论失败

**症状：**
```
Failed to post reply
```

**可能原因：**
1. 账号被限制
2. 推文作者屏蔽了您
3. 推文已被删除
4. 达到 Twitter 速率限制

**解决方法：**

1. **检查账号状态：**
   - 登录 Twitter 查看是否有通知

2. **减少评论频率：**
   ```json
   "schedule_interval": 2,
   "schedule_type": "hourly"
   ```

3. **等待一段时间后重试**

---

## 网络问题

### 错误：连接超时

**症状：**
```
TimeoutException: Message: timeout
```

**解决方法：**

1. **检查网络连接**

2. **检查防火墙设置：**
   - 允许 Python 和浏览器访问网络

3. **如果使用代理：**
   ```json
   "proxy": "http://proxy.example.com:8080"
   ```
   （需要在代码中添加代理支持）

4. **尝试更换 DNS：**
   - Google DNS: 8.8.8.8, 8.8.4.4
   - Cloudflare DNS: 1.1.1.1, 1.0.0.1

---

## 日志分析

### 查看详细日志

日志文件位置：`logs/twitter_auto_comment_YYYYMMDD.log`

**日志级别：**
- INFO: 正常信息
- WARNING: 警告
- ERROR: 错误

**关键信息：**
- 配置加载状态
- 登录结果
- 元素定位过程
- 错误堆栈

### 常见日志错误

1. **"NoSuchElementException"**
   - 元素定位失败
   - 可能是页面结构变化或加载未完成

2. **"TimeoutException"**
   - 操作超时
   - 增加 wait_timeout

3. **"WebDriverException"**
   - 浏览器驱动问题
   - 更新浏览器和驱动

---

## 获取帮助

如果以上方法都无法解决问题：

1. **收集信息：**
   - Python 版本
   - 浏览器版本
   - 完整错误信息
   - 日志文件内容

2. **检查日志文件：**
   - 查看 logs 文件夹中的详细日志

3. **创建最小测试案例：**
   - 使用默认配置测试
   - 排除配置问题

---

## 预防性建议

1. **定期更新：**
   - 更新 Python 包
   - 更新浏览器

2. **备份配置：**
   - 保存 config.json 副本

3. **监控日志：**
   - 定期检查日志文件
   - 及早发现问题

4. **测试环境：**
   - 先用测试账号验证
   - 确认无误后再用正式账号
