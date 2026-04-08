# -*- coding: utf-8 -*-
"""
使用Playwright浏览器自动化获取网页内容
"""
import sys
import io
import json
import asyncio
from datetime import datetime, timedelta
from typing import List, Dict

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("需要安装playwright: pip install playwright")
    print("然后运行: playwright install chromium")
    sys.exit(1)

async def fetch_page_content(url: str, wait_time: int = 3) -> str:
    """使用浏览器获取页面内容"""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        try:
            print(f"正在访问: {url}")
            await page.goto(url, wait_until='networkidle', timeout=30000)
            await page.wait_for_timeout(wait_time * 1000)
            
            # 获取页面内容
            content = await page.content()
            return content
        except Exception as e:
            print(f"访问失败: {str(e)}")
            return None
        finally:
            await browser.close()

async def fetch_all_sources():
    """获取所有数据源"""
    from config import MONITOR_SOURCES
    from bs4 import BeautifulSoup
    import re
    
    all_announcements = []
    
    for source in MONITOR_SOURCES:
        print(f"\n{'='*60}")
        print(f"正在爬取: {source['name']}")
        print(f"URL: {source['url']}")
        print('='*60)
        
        content = await fetch_page_content(source['url'])
        
        if content:
            soup = BeautifulSoup(content, 'html5lib')
            
            # 查找所有链接
            links = soup.find_all('a', href=True)
            
            announcements = []
            for link in links:
                title = link.get_text(strip=True)
                href = link.get('href', '')
                
                # 跳过空标题或过短标题
                if not title or len(title) < 5:
                    continue
                
                # 检查是否包含关键词
                # 1. 保障性租赁住房相关
                rental_keywords = ["保障性租赁住房", "保租房"]
                # 2. 配售型保障住房相关
                sale_keywords = ["安居型商品房", "人才住房", "配售", "住保售"]
                
                has_keyword = False
                housing_type = None
                
                # 检查保障性租赁住房
                for keyword in rental_keywords:
                    if keyword in title:
                        has_keyword = True
                        housing_type = "租赁"
                        break
                
                # 检查配售型保障住房
                if not has_keyword:
                    for keyword in sale_keywords:
                        if keyword in title:
                            has_keyword = True
                            housing_type = "配售"
                            break
                
                if not has_keyword:
                    continue
                
                # 过滤掉不需要的信息
                # 1. 过滤公共租赁住房（非保障性租赁住房）
                if housing_type == "租赁":
                    exclude_keywords_1 = ["公共租赁住房", "公租房"]
                    for keyword in exclude_keywords_1:
                        if keyword in title and "保障性租赁住房" not in title:
                            has_keyword = False
                            break
                
                if not has_keyword:
                    continue
                
                # 2. 过滤非新发布的信息（审核结果、选房结果、配租结果等）
                # 对于租赁型，过滤掉这些
                if housing_type == "租赁":
                    exclude_keywords_2 = [
                        "轮候申请核查合格",
                        "选房结果",
                        "配租结果",
                        "认租资格终审结果",
                        "认租家庭资格核查结果",
                        "资格核查结果",
                        "需求库拟入库",
                        "选房签约"
                    ]
                    for keyword in exclude_keywords_2:
                        if keyword in title:
                            has_keyword = False
                            break
                
                # 对于配售型，保留所有通知
                # 配售型的所有通知都需要抓取
                
                if not has_keyword:
                    continue
                
                # 拼接完整URL
                from urllib.parse import urljoin
                full_url = urljoin(source['url'], href)
                
                # 提取日期
                date = None
                parent = link.parent
                if parent:
                    parent_text = parent.get_text()
                    date_patterns = [
                        r'\d{4}-\d{2}-\d{2}',
                        r'\d{4}/\d{2}/\d{2}',
                        r'\d{4}\.\d{2}\.\d{2}',
                    ]
                    for pattern in date_patterns:
                        match = re.search(pattern, parent_text)
                        if match:
                            date = match.group()
                            break
                
                announcements.append({
                    "title": title,
                    "url": full_url,
                    "date": date,
                    "source": source['name'],
                    "housing_type": housing_type  # 添加住房类型：租赁或配售
                })
            
            print(f"找到 {len(announcements)} 条相关公告")
            all_announcements.extend(announcements)
            
            # 显示前5条
            for idx, ann in enumerate(announcements[:5], 1):
                print(f"  [{idx}] {ann['title'][:60]}...")
                if ann['date']:
                    print(f"      日期: {ann['date']}")
        else:
            print("获取页面内容失败")
    
    return all_announcements

def filter_rental_housing(announcements: List[Dict]) -> List[Dict]:
    """筛选保障性租赁住房相关公告"""
    rental_keywords = [
        "保障性租赁住房",
        "保租房",
        "配租",
        "认租",
        "住保租",
        "租赁住房",
        "公共租赁住房"
    ]
    
    rental_announcements = []
    for ann in announcements:
        title = ann.get('title', '')
        # 检查是否包含租赁相关关键词
        for keyword in rental_keywords:
            if keyword in title:
                rental_announcements.append(ann)
                break
    
    return rental_announcements

def filter_recent_announcements(announcements: List[Dict], days: int = 30) -> List[Dict]:
    """筛选最近N天的公告"""
    recent_date = datetime.now() - timedelta(days=days)
    recent_announcements = []
    
    for ann in announcements:
        # 如果有日期，检查是否在最近N天内
        if ann.get('date'):
            try:
                ann_date = datetime.strptime(ann['date'], '%Y-%m-%d')
                if ann_date >= recent_date:
                    recent_announcements.append(ann)
            except:
                # 日期解析失败，仍然保留
                recent_announcements.append(ann)
        else:
            # 没有日期的公告也保留（可能是最新的）
            recent_announcements.append(ann)
    
    return recent_announcements

async def main():
    """主函数"""
    print("="*60)
    print("深圳保障性租赁住房信息爬取")
    print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    # 1. 获取所有数据
    all_announcements = await fetch_all_sources()
    
    print(f"\n{'='*60}")
    print(f"总计发现 {len(all_announcements)} 条相关公告")
    print("="*60)
    
    # 2. 筛选保障性租赁住房
    rental_announcements = filter_rental_housing(all_announcements)
    print(f"其中保障性租赁住房相关公告: {len(rental_announcements)} 条")
    
    # 3. 筛选最近一个月的公告
    recent_rental = filter_recent_announcements(rental_announcements, days=30)
    print(f"最近一个月的保障性租赁住房公告: {len(recent_rental)} 条")
    
    # 4. 保存结果
    def save_json(data, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({
                "timestamp": datetime.now().isoformat(),
                "count": len(data),
                "announcements": data
            }, f, ensure_ascii=False, indent=2)
        print(f"已保存: {filename}")
    
    save_json(all_announcements, "data/browser_all_announcements.json")
    save_json(rental_announcements, "data/browser_rental_announcements.json")
    save_json(recent_rental, "data/browser_recent_rental.json")
    
    # 5. 显示结果
    print(f"\n{'='*60}")
    print("最近一个月保障性租赁住房公告:")
    print("="*60)
    
    for idx, ann in enumerate(recent_rental, 1):
        print(f"\n[{idx}] {ann['title']}")
        print(f"    发布日期: {ann.get('date', '未知')}")
        print(f"    来源: {ann.get('source', '未知')}")
        print(f"    链接: {ann['url']}")

if __name__ == "__main__":
    asyncio.run(main())
