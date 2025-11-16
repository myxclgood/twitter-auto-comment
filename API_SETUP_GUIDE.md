# Twitter API 设置指南

如果您想使用 Twitter API 模式而不是 Selenium 模式，请按照本指南操作。

## API 模式 vs Selenium 模式

### Selenium 模式（默认，推荐）
✅ 优点：
- 不需要开发者账号
- 只需要普通 Twitter 账号
- 设置简单

❌ 缺点：
- 需要浏览器
- 速度较慢
- 可能被检测

### API 模式
✅ 优点：
- 更稳定可靠
- 速度快
- 不需要浏览器
- 官方支持

❌ 缺点：
- 需要申请开发者账号
- 有 API 调用限制
- 设置复杂

## 申请 Twitter 开发者账号

### 步骤 1：访问 Twitter Developer Portal

访问：https://developer.twitter.com/

### 步骤 2：创建开发者账号

1. 点击 "Sign up" 或 "Apply for a developer account"
2. 选择账号用途（建议选择 "Hobbyist" → "Exploring the API"）
3. 填写申请表单：
   - 账号使用目的
   - 是否将数据分享给政府机构
   - 等等

### 步骤 3：等待审核

- 通常需要几分钟到几天
- 查收邮件获取审核结果

### 步骤 4：创建应用

1. 登录 Developer Portal
2. 点击 "Projects & Apps" → "Create App"
3. 填写应用信息：
   - App name（应用名称）
   - App description（应用描述）
   
### 步骤 5：生成 API Keys

创建应用后，系统会显示：
- **API Key**（也叫 Consumer Key）
- **API Secret**（也叫 Consumer Secret）

**重要：立即保存这些密钥！它们只显示一次。**

### 步骤 6：生成 Access Token

1. 在应用设置页面
2. 找到 "Keys and tokens" 标签
3. 点击 "Generate" 生成 Access Token 和 Secret

您会得到：
- **Access Token**
- **Access Token Secret**

### 步骤 7：设置应用权限

1. 进入应用设置
2. 找到 "User authentication settings"
3. 点击 "Set up"
4. 配置权限：
   - ✅ Read（读取）
   - ✅ Write（写入）
   - App type: Web App
   
5. 填写回调 URL（可以使用 `http://localhost:3000`）
6. 保存设置

## 配置文件设置

获取所有密钥后，在 `config.json` 中配置：

```json
{
  "automation_method": "api",
  "tweet_url": "https://twitter.com/username/status/1234567890",
  "image_path": "data/comment_image.jpg",
  "comment_text": "可选的评论文字",
  
  "schedule_type": "hourly",
  "schedule_interval": 1,
  
  "twitter_credentials": {
    "api_key": "你的API_Key",
    "api_secret": "你的API_Secret",
    "access_token": "你的Access_Token",
    "access_token_secret": "你的Access_Token_Secret"
  }
}
```

## API 限制说明

### 免费层级限制（Free Tier）

Twitter API v2 免费版有以下限制：

- **Tweet caps:**
  - 发推文：最多 1,500 条/月
  - 读取推文：最多 500,000 条/月

- **Rate limits:**
  - 创建推文：最多 50 次/24小时
  - 媒体上传：最多 50 次/24小时

### 建议

如果使用 API 模式：
1. 不要设置过于频繁的间隔
2. 建议至少间隔 1 小时
3. 每天不超过 20-30 次评论

## 验证 API 设置

创建测试脚本 `test_api.py`：

```python
import tweepy

# 替换为您的密钥
api_key = "your_api_key"
api_secret = "your_api_secret"
access_token = "your_access_token"
access_token_secret = "your_access_token_secret"

# 认证
auth = tweepy.OAuthHandler(api_key, api_secret)
auth.set_access_token(access_token, access_token_secret)
api = tweepy.API(auth)

# 验证
try:
    api.verify_credentials()
    print("✓ API authentication successful!")
    print(f"Logged in as: @{api.verify_credentials().screen_name}")
except Exception as e:
    print(f"✗ Authentication failed: {e}")
```

运行测试：
```bash
python test_api.py
```

## 常见问题

### Q: 无法访问 Twitter Developer Portal

**A:** 可能需要使用 VPN 或代理。

### Q: 申请被拒绝

**A:** 
- 确保 Twitter 账号完整（有头像、简介等）
- 详细说明使用目的
- 保证合法合规使用
- 可以再次申请

### Q: API 调用失败

**A:**
- 检查密钥是否正确
- 确认应用权限设置正确（需要 Read + Write）
- 检查是否超过速率限制

### Q: 403 Forbidden 错误

**A:**
- 应用权限不足（需要 Write 权限）
- Access Token 需要重新生成
- 确认应用设置中已启用 OAuth 1.0a

### Q: 401 Unauthorized 错误

**A:**
- 密钥错误
- Access Token 已过期或被撤销
- 系统时间不正确（影响 OAuth 签名）

## API 模式优化建议

### 1. 错误重试

已在代码中实现，自动处理临时错误。

### 2. 速率限制处理

建议设置：
```json
{
  "schedule_type": "hourly",
  "schedule_interval": 2
}
```

### 3. 监控使用情况

定期检查 Developer Portal 中的使用统计。

### 4. 备用方案

如果 API 不可用，可以切换回 Selenium 模式：
```json
{
  "automation_method": "selenium"
}
```

## 更多资源

- Twitter API 文档: https://developer.twitter.com/en/docs
- Tweepy 文档: https://docs.tweepy.org/
- API 状态: https://api.twitterstat.us/

## 注意事项

1. **遵守 Twitter 政策**
   - 不要滥用 API
   - 不要制造垃圾信息
   - 遵守自动化规则

2. **保护密钥安全**
   - 不要公开分享
   - 不要提交到 Git
   - 定期轮换密钥

3. **监控使用量**
   - 注意配额限制
   - 避免超限被封禁

---

**祝您使用愉快！** 🎉
