"""
配置文件 - 定义监控源和关键词
"""

# 监控的官方网站列表
MONITOR_SOURCES = [
    {
        "name": "深圳市住房和建设局",
        "url": "https://zjj.sz.gov.cn/ztfw/zfbz/tzgg2017/index.html",
        "type": "list_page"
    },
    {
        "name": "南山区住房和建设局",
        "url": "https://www.szns.gov.cn/nsqzjj/gkmlpt/index",
        "type": "list_page"
    },
    {
        "name": "宝安区住房和建设局",
        "url": "https://www.baoan.gov.cn/bajshej/gkmlpt/index",
        "type": "list_page"
    },
    {
        "name": "龙华区住房和建设局",
        "url": "https://www.szlhq.gov.cn/lhzfhjsj/gkmlpt/index",
        "type": "list_page"
    },
    {
        "name": "龙岗区住房和建设局",
        "url": "https://www.lg.gov.cn/bmzz/zjj/xxgk/index.html",
        "type": "list_page"
    },
    {
        "name": "光明区住房和建设局",
        "url": "https://www.szgm.gov.cn/gmzfhjsjcsgx/gkmlpt/index",
        "type": "list_page"
    },
    {
        "name": "罗湖区住房和建设局",
        "url": "https://www.szlh.gov.cn/lhqzfhjsj/gkmlpt/index",
        "type": "list_page"
    }
]

# 监控关键词列表
KEYWORDS = [
    "保障性租赁住房",
    "保租房",
    "配租",
    "认租",
    "房源",
    "住保租",
    "人才配租",
    "面向个人",
    "面向用人单位",
    "面向企业",
    "非保租房转保",
    "公共租赁住房",
    "租赁补贴",
    "住房保障",
    "人才住房"
]

# 请求配置
REQUEST_CONFIG = {
    "timeout": 30,
    "retry_times": 3,
    "retry_delay": 5,
    "headers": {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"
    }
}
