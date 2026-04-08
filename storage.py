"""
数据存储模块 - 负责房源信息的存储和去重
"""
import json
import os
from typing import List, Dict, Set
from datetime import datetime
import hashlib


class DataStorage:
    """数据存储管理器"""
    
    def __init__(self, data_dir: str = "data"):
        """
        初始化存储管理器
        
        Args:
            data_dir: 数据存储目录
        """
        self.data_dir = data_dir
        self.history_file = os.path.join(data_dir, "history.json")
        self.latest_file = os.path.join(data_dir, "latest.json")
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _get_url_hash(self, url: str) -> str:
        """生成URL的唯一哈希值"""
        return hashlib.md5(url.encode()).hexdigest()
    
    def load_history(self) -> Set[str]:
        """
        加载历史记录（已处理的URL哈希集合）
        
        Returns:
            已处理的URL哈希集合
        """
        if not os.path.exists(self.history_file):
            return set()
        
        try:
            with open(self.history_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return set(data.get("processed_urls", []))
        except Exception as e:
            print(f"❌ 加载历史记录失败: {str(e)}")
            return set()
    
    def save_history(self, processed_urls: Set[str]):
        """
        保存历史记录
        
        Args:
            processed_urls: 已处理的URL哈希集合
        """
        try:
            data = {
                "processed_urls": list(processed_urls),
                "last_update": datetime.now().isoformat()
            }
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"❌ 保存历史记录失败: {str(e)}")
    
    def filter_new_announcements(self, announcements: List[Dict]) -> List[Dict]:
        """
        过滤出新的公告（去重）
        
        Args:
            announcements: 公告列表
        
        Returns:
            新公告列表
        """
        history = self.load_history()
        new_announcements = []
        new_urls = set()
        
        for ann in announcements:
            url_hash = self._get_url_hash(ann['url'])
            if url_hash not in history:
                new_announcements.append(ann)
                new_urls.add(url_hash)
        
        # 更新历史记录
        if new_urls:
            history.update(new_urls)
            self.save_history(history)
        
        return new_announcements
    
    def save_latest(self, announcements: List[Dict]):
        """
        保存最新的公告信息
        
        Args:
            announcements: 公告列表
        """
        try:
            data = {
                "timestamp": datetime.now().isoformat(),
                "count": len(announcements),
                "announcements": announcements
            }
            with open(self.latest_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"❌ 保存最新数据失败: {str(e)}")
    
    def load_latest(self) -> List[Dict]:
        """
        加载最新的公告信息
        
        Returns:
            公告列表
        """
        if not os.path.exists(self.latest_file):
            return []
        
        try:
            with open(self.latest_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("announcements", [])
        except Exception as e:
            print(f"❌ 加载最新数据失败: {str(e)}")
            return []
    
    def save_extracted_info(self, announcement: Dict, extracted_info: Dict):
        """
        保存提取的房源信息
        
        Args:
            announcement: 原始公告信息
            extracted_info: LLM提取的结构化信息
        """
        filename = f"extracted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = os.path.join(self.data_dir, filename)
        
        try:
            data = {
                "timestamp": datetime.now().isoformat(),
                "original": announcement,
                "extracted": extracted_info
            }
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"❌ 保存提取信息失败: {str(e)}")


def main():
    """测试存储功能"""
    storage = DataStorage()
    
    # 模拟一些公告数据
    test_announcements = [
        {
            "title": "深圳市2024年保障性租赁住房配租公告",
            "url": "https://example.com/announcement1",
            "date": "2024-01-15",
            "source": "https://zjj.sz.gov.cn"
        },
        {
            "title": "南山区人才住房认租通知",
            "url": "https://example.com/announcement2",
            "date": "2024-01-16",
            "source": "https://www.szns.gov.cn"
        }
    ]
    
    # 测试去重
    new_announcements = storage.filter_new_announcements(test_announcements)
    print(f"✅ 新公告数量: {len(new_announcements)}")
    
    for ann in new_announcements:
        print(f"   - {ann['title']}")


if __name__ == "__main__":
    main()
