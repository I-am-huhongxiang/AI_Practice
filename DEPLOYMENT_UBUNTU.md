# Ubuntu服务器部署指南

## 系统要求

- Ubuntu 18.04 或更高版本
- Python 3.8 或更高版本
- 至少 2GB 内存
- 至少 10GB 磁盘空间

## 部署步骤

### 1. 系统准备

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装必要的系统依赖
sudo apt install -y python3 python3-pip python3-venv \
    build-essential libssl-dev libffi-dev \
    chromium-browser chromium-chromedriver
```

### 2. 上传项目文件

将 `housing_monitor_v3` 目录上传到服务器，例如：

```bash
# 使用scp上传（在本地执行）
scp -r housing_monitor_v3 user@your-server:/home/user/

# 或使用rsync
rsync -avz housing_monitor_v3 user@your-server:/home/user/
```

### 3. 安装Python依赖

```bash
# 进入项目目录
cd /home/user/housing_monitor_v3

# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 安装Playwright
pip install playwright

# 安装Playwright浏览器驱动
playwright install chromium
```

### 4. 配置项目

```bash
# 创建必要的目录
mkdir -p data reports logs

# 设置文件权限
chmod +x setup_cron.sh
chmod +x scheduler.py
```

### 5. 测试运行

```bash
# 激活虚拟环境
source venv/bin/activate

# 测试爬虫
python3 browser_scraper.py

# 测试邮件通知
python3 email_notifier.py

# 测试完整流程
python3 scheduler.py
```

### 6. 设置定时任务

```bash
# 运行定时任务设置脚本
./setup_cron.sh

# 或手动添加cron任务
crontab -e

# 添加以下行（每天凌晨3点执行）
0 3 * * * cd /home/user/housing_monitor_v3 && /home/user/housing_monitor_v3/venv/bin/python3 scheduler.py >> /home/user/housing_monitor_v3/logs/cron.log 2>&1
```

### 7. 验证定时任务

```bash
# 查看cron任务
crontab -l

# 查看日志
tail -f logs/cron.log
```

## 目录结构

```
housing_monitor_v3/
├── browser_scraper.py       # 浏览器爬虫
├── scheduler.py             # 定时任务主控脚本
├── email_notifier.py        # 邮件通知模块
├── config.py                # 配置文件
├── storage.py               # 数据存储模块
├── requirements.txt         # Python依赖
├── setup_cron.sh            # 定时任务设置脚本
├── venv/                    # Python虚拟环境
├── data/                    # 数据目录
│   ├── browser_all_announcements.json
│   ├── browser_rental_announcements.json
│   └── browser_recent_rental.json
├── reports/                 # 报告目录
│   ├── 20260407.json        # 每日数据报告
│   └── 20260407_summary.txt # 每日摘要报告
└── logs/                    # 日志目录
    └── cron.log             # 定时任务日志
```

## 常用命令

### 手动执行

```bash
# 激活虚拟环境
source venv/bin/activate

# 执行监控任务
python3 scheduler.py
```

### 查看日志

```bash
# 查看定时任务日志
tail -f logs/cron.log

# 查看最近100行
tail -n 100 logs/cron.log
```

### 查看报告

```bash
# 查看最新报告
ls -lt reports/ | head

# 查看今天的报告
cat reports/$(date +%Y%m%d)_summary.txt
```

### 重启服务

```bash
# 如果需要重启，直接重新运行即可
# 定时任务会自动执行，无需手动重启
```

## 故障排查

### 1. Playwright安装失败

```bash
# 安装系统依赖
sudo apt install -y \
    libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 \
    libcups2 libdrm2 libxkbcommon0 libxcomposite1 \
    libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2

# 重新安装Playwright
pip install playwright
playwright install chromium
```

### 2. 邮件发送失败

```bash
# 检查邮箱配置
cat email_notifier.py | grep EMAIL_CONFIG

# 测试邮件发送
python3 email_notifier.py
```

### 3. 定时任务不执行

```bash
# 检查cron服务
sudo systemctl status cron

# 检查cron日志
sudo tail -f /var/log/syslog | grep CRON

# 检查脚本权限
ls -l scheduler.py
```

### 4. 内存不足

```bash
# 查看内存使用
free -h

# 如果内存不足，可以增加swap
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

## 安全建议

1. **防火墙配置**
   ```bash
   # 只允许必要的端口
   sudo ufw allow ssh
   sudo ufw enable
   ```

2. **定期备份**
   ```bash
   # 备份数据和报告
   tar -czf backup_$(date +%Y%m%d).tar.gz data/ reports/
   ```

3. **日志轮转**
   ```bash
   # 设置日志轮转
   sudo nano /etc/logrotate.d/housing_monitor
   ```

## 更新维护

### 更新代码

```bash
# 停止定时任务（可选）
crontab -e
# 注释掉相关行

# 更新代码
git pull  # 或重新上传文件

# 重新安装依赖
source venv/bin/activate
pip install -r requirements.txt

# 重启定时任务
crontab -e
# 取消注释
```

### 清理旧数据

```bash
# 删除30天前的报告
find reports/ -name "*.json" -mtime +30 -delete
find reports/ -name "*.txt" -mtime +30 -delete
```

## 监控与告警

### 设置系统监控

```bash
# 安装监控工具
sudo apt install -y htop iotop nethogs

# 查看系统状态
htop
```

### 日志监控

```bash
# 实时监控日志
tail -f logs/cron.log
```

## 联系支持

如有问题，请检查：
1. 系统日志: `/var/log/syslog`
2. 应用日志: `logs/cron.log`
3. Python错误信息

---

部署完成后，系统将每天凌晨3点自动执行监控任务，并发送邮件通知。
