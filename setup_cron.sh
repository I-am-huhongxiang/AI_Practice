#!/bin/bash
# 设置定时任务脚本
# 每天凌晨3点执行保障性住房监控

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 创建cron任务
CRON_JOB="0 3 * * * cd $SCRIPT_DIR && /usr/bin/python3 scheduler.py >> logs/cron.log 2>&1"

# 检查是否已存在相同的cron任务
if crontab -l | grep -q "scheduler.py"; then
    echo "定时任务已存在，跳过添加"
else
    # 添加cron任务
    (crontab -l 2>/dev/null; echo "$CRON_JOB") | crontab -
    echo "定时任务添加成功"
fi

# 显示当前的cron任务
echo ""
echo "当前的cron任务列表:"
echo "=================="
crontab -l
echo "=================="

# 创建日志目录
mkdir -p $SCRIPT_DIR/logs

echo ""
echo "定时任务设置完成！"
echo "任务将在每天凌晨3点执行"
echo "日志文件: $SCRIPT_DIR/logs/cron.log"
