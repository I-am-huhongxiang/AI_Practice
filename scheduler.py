# -*- coding: utf-8 -*-
"""
定时任务主控脚本 - 简化版
"""
import sys
import os
import json
import asyncio
from datetime import datetime, timedelta

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入模块
from browser_scraper import fetch_all_sources, filter_rental_housing, filter_recent_announcements
from email_notifier import send_email_notification

def save_daily_report(announcements, date_str):
    """保存每日报告"""
    reports_dir = "reports"
    if not os.path.exists(reports_dir):
        os.makedirs(reports_dir)
    
    filename = f"{date_str}.json"
    filepath = os.path.join(reports_dir, filename)
    
    data = {
        "date": date_str,
        "timestamp": datetime.now().isoformat(),
        "count": len(announcements),
        "announcements": announcements
    }
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"报告已保存: {filepath}")
    return filepath

def load_previous_report(date_str):
    """加载前一天报告"""
    current_date = datetime.strptime(date_str, '%Y%m%d')
    previous_date = current_date - timedelta(days=1)
    previous_date_str = previous_date.strftime('%Y%m%d')
    
    reports_dir = "reports"
    previous_file = os.path.join(reports_dir, f"{previous_date_str}.json")
    
    if os.path.exists(previous_file):
        try:
            with open(previous_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('announcements', [])
        except:
            return []
    return []

def compare_with_previous(current, previous):
    """对比公告"""
    previous_urls = set(ann['url'] for ann in previous)
    new_announcements = [ann for ann in current if ann['url'] not in previous_urls]
    
    new_rental = [ann for ann in new_announcements if ann.get('housing_type') == '租赁']
    new_sale = [ann for ann in new_announcements if ann.get('housing_type') == '配售']
    
    return {
        'new_rental': new_rental,
        'new_sale': new_sale,
        'total_new': len(new_announcements)
    }

async def main():
    """主函数"""
    print("=" * 80)
    print("深圳保障性住房监控系统 - 定时任务")
    print(f"执行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    # 1. 爬取数据
    print("\n[1/5] 开始爬取数据...")
    all_announcements = await fetch_all_sources()
    print(f"总计发现 {len(all_announcements)} 条公告")
    
    # 2. 筛选
    print("\n[2/5] 筛选保障性租赁住房...")
    rental_announcements = filter_rental_housing(all_announcements)
    print(f"保障性租赁住房: {len(rental_announcements)} 条")
    
    # 3. 筛选最近一个月
    print("\n[3/5] 筛选最近一个月的公告...")
    recent_announcements = filter_recent_announcements(all_announcements, days=30)
    print(f"最近一个月: {len(recent_announcements)} 条")
    
    # 4. 保存报告
    print("\n[4/5] 保存每日报告...")
    date_str = datetime.now().strftime('%Y%m%d')
    report_file = save_daily_report(recent_announcements, date_str)
    
    # 5. 对比
    print("\n[5/5] 对比前一天数据...")
    previous_announcements = load_previous_report(date_str)
    comparison = compare_with_previous(recent_announcements, previous_announcements)
    
    print(f"新增公告: {comparison['total_new']} 条")
    if comparison['new_rental']:
        print(f"  - 新增租赁型: {len(comparison['new_rental'])} 条")
    if comparison['new_sale']:
        print(f"  - 新增配售型: {len(comparison['new_sale'])} 条")
    
    # 6. 发送邮件
    if comparison['total_new'] > 0:
        print("\n发现新增公告，准备发送邮件通知...")
        try:
            summary = f"发现{comparison['total_new']}条新公告"
            send_email_notification(summary, comparison)
            print("邮件通知已发送")
        except Exception as e:
            print(f"邮件发送失败: {str(e)}")
    else:
        print("\n无新增公告，不发送邮件通知")
    
    print("\n" + "=" * 80)
    print("定时任务执行完成")
    print("=" * 80)

if __name__ == "__main__":
    asyncio.run(main())
