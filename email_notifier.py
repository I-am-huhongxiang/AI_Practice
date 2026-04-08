# -*- coding: utf-8 -*-
"""
邮件通知模块
"""
import sys
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import Dict

# 邮箱配置
EMAIL_CONFIG = {
    "smtp_server": "smtp.qq.com",
    "smtp_port": 587,
    "sender": "871304341@qq.com",
    "password": "fzsnyyxzjiocbbej",  # QQ邮箱授权码
    "receiver": "871304341@qq.com"
}

def send_email_notification(summary: str, comparison: Dict):
    """
    发送邮件通知
    
    Args:
        summary: 摘要报告文本
        comparison: 对比结果
    """
    # 创建邮件
    msg = MIMEMultipart()
    
    # 邮件主题
    new_rental_count = len(comparison.get('new_rental', []))
    new_sale_count = len(comparison.get('new_sale', []))
    subject = f"【深圳保障性住房】发现{comparison['total_new']}条新公告 (租赁{new_rental_count}条, 配售{new_sale_count}条) - {datetime.now().strftime('%Y-%m-%d')}"
    
    msg['Subject'] = subject
    msg['From'] = EMAIL_CONFIG['sender']
    msg['To'] = EMAIL_CONFIG['receiver']
    
    # 邮件正文
    body = f"""
您好！

深圳保障性住房监控系统发现新的公告信息，详情如下：

{summary}

---
此邮件由系统自动发送，请勿回复。
如有疑问，请联系管理员。

发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
    
    msg.attach(MIMEText(body, 'plain', 'utf-8'))
    
    # 发送邮件
    try:
        print(f"正在连接SMTP服务器: {EMAIL_CONFIG['smtp_server']}:{EMAIL_CONFIG['smtp_port']}")
        server = smtplib.SMTP(EMAIL_CONFIG['smtp_server'], EMAIL_CONFIG['smtp_port'])
        
        print("启动TLS加密...")
        server.starttls()
        
        print("登录邮箱...")
        server.login(EMAIL_CONFIG['sender'], EMAIL_CONFIG['password'])
        
        print("发送邮件...")
        server.send_message(msg)
        
        print("关闭连接...")
        server.quit()
        
        print(f"邮件发送成功!")
        print(f"   收件人: {EMAIL_CONFIG['receiver']}")
        print(f"   主题: {subject}")
        
    except Exception as e:
        print(f"邮件发送失败: {str(e)}")
        raise

def send_test_email():
    """发送测试邮件"""
    print("发送测试邮件...")
    
    test_summary = """
================================================================================
测试邮件
================================================================================
这是一封测试邮件，用于验证邮件配置是否正确。

如果您收到这封邮件，说明邮件配置成功！
================================================================================
"""
    
    test_comparison = {
        'total_new': 1,
        'new_rental': [{'title': '测试公告', 'source': '测试', 'url': 'http://test.com'}],
        'new_sale': []
    }
    
    send_email_notification(test_summary, test_comparison)

if __name__ == "__main__":
    send_test_email()
