# 深圳保租房源自动监控系统

自动监控深圳市保障性租赁住房信息，第一时间发现新房源并通过邮件通知。

## 功能特性

- **自动监控**：每小时自动爬取深圳各区住建局官网
- **智能提取**：使用DeepSeek大模型提取房源关键信息
- **邮件通知**：新房源第一时间邮件通知
- **去重存储**：避免重复通知，记录历史数据
- **免费运行**：基于GitHub Actions，零服务器成本

## 项目结构

```
shenzhen-housing-monitor/
├── config.py           # 配置文件（监控源、关键词）
├── scraper.py          # 网页爬取模块
├── storage.py          # 数据存储模块
├── llm_extractor.py    # LLM信息提取模块
├── notifier.py         # 邮件通知模块
├── main.py             # 主程序
├── requirements.txt    # 依赖包
├── .env.example        # 环境变量示例
├── .github/
│   └── workflows/
│       └── monitor.yml # GitHub Actions配置
└── data/               # 数据存储目录
    ├── history.json    # 历史记录
    └── latest.json     # 最新数据
```

## 快速开始

### 1. 本地测试

#### 安装依赖
```bash
pip install -r requirements.txt
```

#### 配置环境变量
复制 `.env.example` 为 `.env` 并填写配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件：
```ini
# DeepSeek API配置
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com

# 邮件配置（QQ邮箱）
SMTP_SERVER=smtp.qq.com
SMTP_PORT=587
EMAIL_USER=your_email@qq.com
EMAIL_PASSWORD=your_auth_code  # QQ邮箱授权码，不是密码
EMAIL_RECEIVER=871304341@qq.com
```

#### 运行监控
```bash
# 单次运行
python main.py

# 持续运行（每小时）
python main.py --continuous --interval 1

# 测试邮件配置
python main.py --test-email
```

### 2. GitHub Actions部署（推荐）

#### 步骤1：创建GitHub仓库
1. 在GitHub创建新仓库
2. 上传项目代码

#### 步骤2：配置Secrets
在仓库设置中添加以下Secrets（Settings → Secrets and variables → Actions）：

| Secret名称 | 说明 | 示例值 |
|-----------|------|--------|
| `DEEPSEEK_API_KEY` | DeepSeek API密钥 | `sk-xxxxx` |
| `DEEPSEEK_BASE_URL` | DeepSeek API地址 | `https://api.deepseek.com` |
| `SMTP_SERVER` | SMTP服务器 | `smtp.qq.com` |
| `SMTP_PORT` | SMTP端口 | `587` |
| `EMAIL_USER` | 发件邮箱 | `your@qq.com` |
| `EMAIL_PASSWORD` | 邮箱授权码 | `xxxxxxxx` |
| `EMAIL_RECEIVER` | 收件邮箱 | `871304341@qq.com` |

#### 步骤3：启用Actions
1. 进入Actions页面
2. 启用workflow
3. 可手动触发测试

## 配置说明

### 获取DeepSeek API密钥
1. 访问 [DeepSeek官网](https://www.deepseek.com/)
2. 注册账号并登录
3. 在API密钥页面创建新密钥
4. 成本极低：约0.001元/次请求

### 获取QQ邮箱授权码
1. 登录QQ邮箱网页版
2. 设置 → 账户 → POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务
3. 开启"POP3/SMTP服务"
4. 生成授权码（16位字符）
5. 使用授权码作为EMAIL_PASSWORD

### 自定义监控关键词
编辑 `config.py` 中的 `KEYWORDS` 列表：

```python
KEYWORDS = [
    "保障性租赁住房",
    "保租房",
    "配租",
    # 添加更多关键词...
]
```

### 自定义监控源
编辑 `config.py` 中的 `MONITOR_SOURCES` 列表：

```python
MONITOR_SOURCES = [
    {
        "name": "网站名称",
        "url": "网站URL",
        "type": "list_page"
    },
    # 添加更多数据源...
]
```

## 监控范围

当前监控以下官方网站：

1. 深圳市住房和建设局
2. 南山区住房和建设局
3. 宝安区住房和建设局
4. 龙华区住房和建设局
5. 龙岗区住房和建设局
6. 光明区住房和建设局
7. 罗湖区住房和建设局

## 工作流程

```
1. GitHub Actions定时触发（每小时）
   ↓
2. 爬取各官网公告列表
   ↓
3. 关键词过滤相关公告
   ↓
4. 去重（对比历史记录）
   ↓
5. 获取新公告详情
   ↓
6. LLM提取关键信息
   ↓
7. 发送邮件通知
   ↓
8. 保存数据到仓库
```

## 邮件通知示例

```
主题：🏠 深圳保租房源通知 - 发现1条新房源 (2024-01-15 10:00)

【房源 1】
【房源名称】西丽人才安居小区
【位置】南山区西丽街道
【房源数量】500套
【租金价格】25-35元/平方米·月
【房源类型】保障性租赁住房
【申请时间】2024年1月15日至2024年1月25日
【申请资格】深圳市户籍、家庭人均年收入不超过15万元、无自有住房
【申请方式】通过"i深圳"APP在线申请
【面向对象】个人

原文标题：深圳市2024年第一批保障性租赁住房配租公告
详情链接：https://zjj.sz.gov.cn/...
```

## 常见问题

### Q: 为什么选择DeepSeek而不是GPT？
A: DeepSeek成本低（约为GPT的1/10）、中文理解能力强、响应速度快，非常适合此类任务。

### Q: 监控频率可以调整吗？
A: 可以。修改 `.github/workflows/monitor.yml` 中的cron表达式：
```yaml
schedule:
  - cron: '0 */2 * * *'  # 每2小时执行
```

### Q: 如何添加新的监控网站？
A: 在 `config.py` 的 `MONITOR_SOURCES` 中添加新源即可，系统会自动适配。

### Q: 邮件发送失败怎么办？
A: 检查：
1. 邮箱授权码是否正确
2. SMTP服务器和端口是否正确
3. 是否开启了SMTP服务

### Q: 如何查看历史数据？
A: 查看 `data/history.json` 和 `data/latest.json` 文件。

## 技术栈

- **Python 3.10**：主要开发语言
- **requests + BeautifulSoup**：网页爬取
- **DeepSeek API**：LLM信息提取
- **SMTP**：邮件发送
- **GitHub Actions**：定时任务调度

## 注意事项

1. 请合理使用，避免频繁请求给政府网站造成压力
2. 建议使用GitHub Actions而非本地持续运行
3. 定期检查监控是否正常，网站结构可能变化
4. API密钥和邮箱授权码请妥善保管，不要泄露

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！
