# 深圳保障性住房监控系统 V3

## 系统概述

本系统用于自动监控深圳市保障性住房信息，包括：
- **保障性租赁住房**：新发布/新上线的配租通告
- **配售型保障住房**：所有配售型保障住房通知（安居型商品房、人才住房等）

## 主要功能

1. **自动爬取**：每天凌晨3点自动爬取深圳市及各区住建局官网
2. **智能筛选**：过滤干扰信息，只保留关键公告
3. **对比分析**：与前一天数据对比，识别新增公告
4. **邮件通知**：发现新公告时自动发送邮件通知
5. **数据存储**：按日期保存历史数据，便于追溯

## 监控范围

- 深圳市住房和建设局
- 南山区住房和建设局
- 宝安区住房和建设局
- 龙华区住房和建设局
- 龙岗区住房和建设局
- 光明区住房和建设局
- 罗湖区住房和建设局

## 文件结构

```
housing_monitor_v3/
├── browser_scraper.py       # 浏览器爬虫模块
├── scheduler.py             # 定时任务主控脚本
├── email_notifier.py        # 邮件通知模块
├── config.py                # 配置文件
├── storage.py               # 数据存储模块
├── requirements.txt         # Python依赖
├── setup_cron.sh            # 定时任务设置脚本
├── DEPLOYMENT_UBUNTU.md     # Ubuntu部署指南
├── data/                    # 数据目录
├── reports/                 # 报告目录
│   └── YYYYMMDD.json        # 每日数据报告
└── logs/                    # 日志目录
    └── cron.log             # 定时任务日志
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
pip install playwright
playwright install chromium
```

### 2. 测试运行

```bash
# 测试爬虫
python browser_scraper.py

# 测试邮件
python email_notifier.py

# 测试完整流程
python scheduler.py
```

### 3. 设置定时任务

```bash
# Linux/Mac
./setup_cron.sh

# 或手动添加cron任务
crontab -e
# 添加：0 3 * * * cd /path/to/housing_monitor_v3 && python scheduler.py
```

## Ubuntu部署

详细部署步骤请参考：[DEPLOYMENT_UBUNTU.md](DEPLOYMENT_UBUNTU.md)

### 快速部署

```bash
# 1. 安装系统依赖
sudo apt update && sudo apt install -y python3 python3-pip chromium-browser

# 2. 安装Python依赖
pip3 install -r requirements.txt
pip3 install playwright
playwright install chromium

# 3. 设置定时任务
./setup_cron.sh
```

## 邮件配置

邮件配置在 `email_notifier.py` 中：

```python
EMAIL_CONFIG = {
    "smtp_server": "smtp.qq.com",
    "smtp_port": 587,
    "sender": "871304341@qq.com",
    "password": "fzsnyyxzjiocbbej",  # QQ邮箱授权码
    "receiver": "871304341@qq.com"
}
```

## 数据说明

### 筛选规则

**保障性租赁住房**：
- ✅ 保留：新发布/新上线的配租通告
- ❌ 过滤：公共租赁住房（非保障性）
- ❌ 过滤：轮候申请核查、选房结果、配租结果等

**配售型保障住房**：
- ✅ 保留：所有配售型保障住房通知
- 包括：安居型商品房、人才住房、配售通告等

### 数据格式

每条公告包含以下字段：
```json
{
  "title": "公告标题",
  "url": "公告链接",
  "date": "发布日期",
  "source": "发布机构",
  "housing_type": "租赁/配售"
}
```

## 报告说明

### 每日报告

- 文件名：`YYYYMMDD.json`
- 位置：`reports/` 目录
- 内容：当天发现的所有公告

### 邮件通知

当发现新公告时，系统会自动发送邮件，包含：
- 新增公告数量
- 新增公告详情
- 公告链接

## 常见问题

### 1. Playwright安装失败

```bash
# 安装系统依赖
sudo apt install -y libnss3 libnspr4 libatk1.0-0

# 重新安装
playwright install chromium
```

### 2. 邮件发送失败

检查：
- 邮箱授权码是否正确
- SMTP服务器和端口是否正确
- 网络连接是否正常

### 3. 定时任务不执行

```bash
# 检查cron服务
sudo systemctl status cron

# 查看日志
tail -f logs/cron.log
```

## 更新日志

### V3 (2026-04-08)
- ✨ 新增配售型保障住房监控
- ✨ 新增定时任务功能
- ✨ 新增邮件通知功能
- ✨ 新增数据对比功能
- ✨ 新增Ubuntu部署支持
- 🐛 修复编码问题
- 📝 完善文档

## 技术栈

- Python 3.8+
- Playwright（浏览器自动化）
- BeautifulSoup（HTML解析）
- SMTP（邮件发送）
- Cron（定时任务）

## 许可证

MIT License

## 联系方式

如有问题，请查看：
- Ubuntu部署指南：[DEPLOYMENT_UBUNTU.md](DEPLOYMENT_UBUNTU.md)
- 系统日志：`logs/cron.log`
- 数据报告：`reports/` 目录
