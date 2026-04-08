"""
主监控程序 - 协调各模块完成房源监控流程
"""
import sys
import time
from datetime import datetime
from typing import List, Dict

from config import MONITOR_SOURCES
from scraper import HousingScraper
from storage import DataStorage
from llm_extractor import LLMExtractor
from notifier import EmailNotifier


class HousingMonitor:
    """房源监控主控制器"""
    
    def __init__(self):
        """初始化各模块"""
        print("🏠 深圳保租房源监控系统启动")
        print(f"⏰ 启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        self.scraper = HousingScraper()
        self.storage = DataStorage()
        self.extractor = None  # 延迟初始化，避免API配置问题
        self.notifier = None   # 延迟初始化
    
    def _init_extractor(self):
        """延迟初始化LLM提取器"""
        if self.extractor is None:
            try:
                self.extractor = LLMExtractor()
            except Exception as e:
                print(f"❌ LLM提取器初始化失败: {str(e)}")
                return False
        return True
    
    def _init_notifier(self):
        """延迟初始化邮件通知器"""
        if self.notifier is None:
            try:
                self.notifier = EmailNotifier()
            except Exception as e:
                print(f"❌ 邮件通知器初始化失败: {str(e)}")
                return False
        return True
    
    def run_monitor_cycle(self) -> List[Dict]:
        """
        执行一次监控周期
        
        Returns:
            新发现的房源列表
        """
        print("\n" + "=" * 60)
        print("🔍 开始监控周期")
        print("=" * 60)
        
        # 1. 爬取所有数据源
        all_announcements = []
        for source in MONITOR_SOURCES:
            try:
                announcements = self.scraper.scrape_source(source)
                all_announcements.extend(announcements)
                time.sleep(2)  # 避免请求过快
            except Exception as e:
                print(f"❌ 爬取 {source['name']} 失败: {str(e)}")
        
        print(f"\n📊 总计发现 {len(all_announcements)} 条相关公告")
        
        # 2. 去重过滤
        new_announcements = self.storage.filter_new_announcements(all_announcements)
        print(f"🆕 其中新公告 {len(new_announcements)} 条")
        
        if not new_announcements:
            print("✅ 本次监控未发现新房源")
            return []
        
        # 3. 提取详细信息
        print("\n📝 正在提取房源详细信息...")
        processed_housings = []
        
        for idx, ann in enumerate(new_announcements, 1):
            print(f"\n[{idx}/{len(new_announcements)}] 处理: {ann['title'][:50]}...")
            
            # 获取详情页内容
            detail_content = self.scraper.get_announcement_detail(ann['url'])
            
            # 使用LLM提取信息
            extracted_info = None
            summary = None
            
            if self._init_extractor() and detail_content:
                extracted_info = self.extractor.extract_housing_info(
                    ann['title'], 
                    detail_content
                )
                
                if extracted_info:
                    # 生成邮件摘要
                    summary = self.extractor.summarize_for_email(
                        extracted_info,
                        ann['title'],
                        ann['url']
                    )
                    
                    # 保存提取结果
                    self.storage.save_extracted_info(ann, extracted_info)
            
            # 如果提取失败，使用基本信息
            if not summary:
                summary = f"""
房源公告：{ann['title']}
发布日期：{ann.get('date', '未知')}
详情链接：{ann['url']}
（详细信息提取失败，请查看原文）
"""
            
            processed_housings.append({
                "title": ann['title'],
                "url": ann['url'],
                "date": ann.get('date'),
                "summary": summary,
                "extracted_info": extracted_info
            })
            
            time.sleep(1)  # 避免API调用过快
        
        # 4. 发送邮件通知
        if processed_housings and self._init_notifier():
            print("\n📧 正在发送邮件通知...")
            self.notifier.send_housing_notification(processed_housings)
        
        # 5. 保存最新数据
        self.storage.save_latest(processed_housings)
        
        print("\n✅ 监控周期完成")
        return processed_housings
    
    def run(self, continuous: bool = False, interval_hours: int = 1):
        """
        运行监控
        
        Args:
            continuous: 是否持续运行
            interval_hours: 监控间隔（小时）
        """
        try:
            if continuous:
                print(f"🔄 持续监控模式，间隔 {interval_hours} 小时")
                while True:
                    self.run_monitor_cycle()
                    next_time = datetime.now().timestamp() + interval_hours * 3600
                    next_time_str = datetime.fromtimestamp(next_time).strftime('%Y-%m-%d %H:%M:%S')
                    print(f"\n⏰ 下次监控时间: {next_time_str}")
                    time.sleep(interval_hours * 3600)
            else:
                self.run_monitor_cycle()
                
        except KeyboardInterrupt:
            print("\n\n⚠️ 监控已停止")
        except Exception as e:
            print(f"\n❌ 监控异常: {str(e)}")
            raise


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='深圳保租房源监控系统')
    parser.add_argument('--continuous', action='store_true', help='持续监控模式')
    parser.add_argument('--interval', type=int, default=1, help='监控间隔（小时）')
    parser.add_argument('--test-email', action='store_true', help='测试邮件配置')
    
    args = parser.parse_args()
    
    # 测试邮件配置
    if args.test_email:
        try:
            notifier = EmailNotifier()
            notifier.send_test_email()
        except Exception as e:
            print(f"❌ 邮件测试失败: {str(e)}")
        return
    
    # 运行监控
    monitor = HousingMonitor()
    monitor.run(continuous=args.continuous, interval_hours=args.interval)


if __name__ == "__main__":
    main()
