"""
邮件通知模块 - 发送房源信息邮件通知
"""
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict
from dotenv import load_dotenv
from datetime import datetime


class EmailNotifier:
    """邮件通知器"""
    
    def __init__(self):
        """初始化邮件配置"""
        load_dotenv()
        
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.qq.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.email_user = os.getenv("EMAIL_USER")
        self.email_password = os.getenv("EMAIL_PASSWORD")
        self.email_receiver = os.getenv("EMAIL_RECEIVER")
        
        if not all([self.email_user, self.email_password, self.email_receiver]):
            raise ValueError("❌ 邮件配置不完整，请检查环境变量")
    
    def send_notification(self, subject: str, content: str) -> bool:
        """
        发送邮件通知
        
        Args:
            subject: 邮件主题
            content: 邮件内容
        
        Returns:
            发送是否成功
        """
        try:
            # 创建邮件对象
            message = MIMEMultipart()
            message['From'] = self.email_user
            message['To'] = self.email_receiver
            message['Subject'] = subject
            
            # 添加邮件正文
            message.attach(MIMEText(content, 'plain', 'utf-8'))
            
            # 发送邮件
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # 启用TLS加密
                server.login(self.email_user, self.email_password)
                server.send_message(message)
            
            print(f"✅ 邮件发送成功: {subject}")
            return True
            
        except Exception as e:
            print(f"❌ 邮件发送失败: {str(e)}")
            return False
    
    def send_housing_notification(self, housing_list: List[Dict]) -> bool:
        """
        发送房源通知邮件
        
        Args:
            housing_list: 房源信息列表，每项包含:
                - title: 标题
                - url: 链接
                - summary: 摘要信息
                - extracted_info: 提取的结构化信息
        
        Returns:
            发送是否成功
        """
        if not housing_list:
            print("⚠️ 没有新房源需要通知")
            return False
        
        # 构建邮件主题
        count = len(housing_list)
        subject = f"🏠 深圳保租房源通知 - 发现{count}条新房源 ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
        
        # 构建邮件内容
        content_parts = [
            "=" * 60,
            f"深圳保障性租赁住房监控通知",
            f"发现时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"新房源数量: {count}",
            "=" * 60,
            ""
        ]
        
        for idx, housing in enumerate(housing_list, 1):
            content_parts.append(f"\n【房源 {idx}】")
            content_parts.append(housing.get('summary', '无摘要信息'))
            content_parts.append("-" * 60)
        
        content_parts.append("\n" + "=" * 60)
        content_parts.append("此邮件由深圳保租房源监控系统自动发送")
        content_parts.append("请及时查看并申请，祝您申请顺利！")
        content_parts.append("=" * 60)
        
        content = "\n".join(content_parts)
        
        return self.send_notification(subject, content)
    
    def send_test_email(self) -> bool:
        """发送测试邮件"""
        subject = "🏠 深圳保租房源监控 - 测试邮件"
        content = f"""
这是一封测试邮件，用于验证邮件配置是否正确。

发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

如果您收到此邮件，说明邮件配置成功！

---
深圳保租房源监控系统
"""
        return self.send_notification(subject, content)


def main():
    """测试邮件发送功能"""
    try:
        notifier = EmailNotifier()
        
        # 发送测试邮件
        print("正在发送测试邮件...")
        success = notifier.send_test_email()
        
        if success:
            print("✅ 测试邮件发送成功，请检查收件箱")
        else:
            print("❌ 测试邮件发送失败")
            
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")


if __name__ == "__main__":
    main()
