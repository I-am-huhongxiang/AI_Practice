# 深圳保障性租赁住房监控系统 V3

## 版本说明

这是深圳保障性租赁住房监控系统的第三版，主要改进：

### 主要改进

1. **使用Playwright浏览器自动化**
   - 解决了SSL证书问题，成功爬取所有7个区的住建局网站
   - 比requests方案更稳定可靠
   - 支持JavaScript渲染的页面

2. **完整的数据采集**
   - 成功爬取深圳市、南山区、宝安区、龙华区、龙岗区、光明区、罗湖区共7个网站
   - 发现22条保障性租赁住房相关公告
   - 筛选出4个可申请的保障性租赁住房项目

3. **详细的报告生成**
   - 自动生成详细的分析报告
   - 包含申请资格、申请流程等实用信息
   - 提供官方链接和联系方式

## 文件结构

```
housing_monitor_v3/
├── config.py                    # 配置文件
├── browser_scraper.py           # 浏览器爬虫模块（Playwright）✨
├── storage.py                   # 数据存储模块
├── llm_extractor.py             # LLM信息提取模块
├── notifier.py                  # 邮件通知模块
├── main.py                      # 主程序
├── generate_final_report.py     # 详细报告生成脚本 ✨
├── requirements.txt             # 依赖包
├── README.md                    # 原始说明文档
├── README_v3.md                 # 本文档
├── data/                        # 数据目录
│   ├── browser_all_announcements.json      # 浏览器爬取的所有公告 ✨
│   ├── browser_rental_announcements.json   # 浏览器爬取的租赁公告 ✨
│   └── browser_recent_rental.json          # 浏览器爬取的最近公告 ✨
└── 保障性租赁住房详细报告_20260407_171821.txt      # 详细报告 ✨
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
pip install playwright
python -m playwright install chromium
```

### 2. 运行浏览器爬虫

```bash
python browser_scraper.py
```

### 3. 生成详细报告

```bash
python generate_final_report.py
```

## 最新发现（2026-04-07）

### 可申请的保障性租赁住房项目

1. **宝安区公共租赁住房配租（住保租〔2026〕003号）**
   - 面向符合收入财产限额标准的宝安户籍在册轮候人
   - 详情：https://www.baoan.gov.cn/bajshej/gkmlpt/content/12/12713/post_12713188.html

2. **罗湖区公共租赁住房配租（住保租〔2026〕002号）**
   - 2026年度第一批，已进入终审结果及选房签约阶段
   - 详情：https://www.szlh.gov.cn/lhqzfhjsj/gkmlpt/content/12/12724/post_12724529.html

3. **南山区保障性租赁住房项目认定（2026年第二批）**
   - 新的保障性租赁住房项目被认定
   - 详情：https://www.szns.gov.cn/nsqzjj/gkmlpt/content/12/12705/post_12705859.html

4. **光明区保障性租赁住房（2025年第四批次）**
   - 已公布认租资格终审结果，进入选房签约阶段
   - 详情：https://www.szgm.gov.cn/gmzfhjsjcsgx/gkmlpt/content/12/12672/post_12672023.html

## 技术栈

- **Python 3.11**：主要开发语言
- **Playwright**：浏览器自动化（新增）✨
- **requests + BeautifulSoup**：网页爬取（备用）
- **DeepSeek API**：LLM信息提取
- **SMTP**：邮件发送

## 注意事项

1. Playwright需要下载浏览器驱动（约300MB）
2. 首次运行需要安装依赖和浏览器驱动
3. 建议定期运行以获取最新信息
4. 申请保障性租赁住房不收取任何费用，谨防诈骗

## 更新日志

### V3 (2026-04-07)
- ✨ 新增Playwright浏览器爬虫模块
- ✨ 成功爬取所有7个区的住建局网站
- ✨ 新增详细报告生成功能
- ✨ 发现4个可申请的保障性租赁住房项目
- 🐛 修复SSL证书问题
- 📝 完善文档和报告

### V2
- 基础爬虫功能
- LLM信息提取
- 邮件通知

### V1
- 初始版本

## 联系方式

如有问题，请查看官方渠道：
- 深圳市住房和建设局官网：https://zjj.sz.gov.cn
- "i深圳"APP住房保障服务模块
- "深圳住房保障"官方微信公众号
