# -*- coding: utf-8 -*-
"""
生成保障性租赁住房详细报告
"""
import sys
import io
import json
from datetime import datetime

# 设置标准输出编码
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def generate_detailed_report():
    """生成详细报告"""
    
    # 读取数据
    with open('data/browser_recent_rental.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    announcements = data['announcements']
    
    # 构建报告
    report_lines = []
    report_lines.append("=" * 80)
    report_lines.append("深圳市保障性租赁住房信息详细报告")
    report_lines.append("=" * 80)
    report_lines.append(f"报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("数据来源: 深圳市及各区住房和建设局官网")
    report_lines.append("监控时间范围: 最近30天")
    report_lines.append(f"总计发现公告: {len(announcements)} 条")
    report_lines.append("")
    
    if len(announcements) == 0:
        report_lines.append("=" * 80)
        report_lines.append("一、重要发现")
        report_lines.append("=" * 80)
        report_lines.append("")
        report_lines.append("最近30天内未发现新的保障性租赁住房配租通告。")
        report_lines.append("")
        report_lines.append("建议持续关注以下官方渠道：")
        report_lines.append("1. 深圳市住房和建设局官网: https://zjj.sz.gov.cn")
        report_lines.append("2. \"i深圳\"APP住房保障服务模块")
        report_lines.append("3. \"深圳住房保障\"官方微信公众号")
        report_lines.append("4. 各区住房和建设局官网")
    else:
        report_lines.append("=" * 80)
        report_lines.append("一、重要发现 - 新发布/新上线的保障性租赁住房项目")
        report_lines.append("=" * 80)
        report_lines.append("")
        report_lines.append("经过筛选，发现以下新发布/新上线的保障性租赁住房相关公告：")
        report_lines.append("")
        
        for idx, ann in enumerate(announcements, 1):
            report_lines.append(f"【公告 {idx}】")
            report_lines.append(f"标题: {ann['title']}")
            report_lines.append(f"发布机构: {ann.get('source', '未知')}")
            if ann.get('date'):
                report_lines.append(f"发布日期: {ann['date']}")
            report_lines.append(f"详情链接: {ann['url']}")
            report_lines.append("")
    
    # 添加申请资格说明
    report_lines.append("=" * 80)
    report_lines.append("二、申请资格一般要求（仅供参考，具体以各公告为准）")
    report_lines.append("=" * 80)
    report_lines.append("")
    report_lines.append("1. 户籍要求:")
    report_lines.append("   - 具有深圳市户籍（部分项目要求本区户籍）")
    report_lines.append("   - 家庭成员户籍要求根据具体项目而定")
    report_lines.append("")
    report_lines.append("2. 收入财产限制:")
    report_lines.append("   - 家庭人均年收入不超过规定标准")
    report_lines.append("   - 家庭财产总额不超过规定标准")
    report_lines.append("   - 具体标准以各项目公告为准")
    report_lines.append("")
    report_lines.append("3. 住房情况:")
    report_lines.append("   - 在深圳市无自有住房")
    report_lines.append("   - 未正在租住公共租赁住房")
    report_lines.append("   - 未享受过住房保障优惠政策")
    report_lines.append("")
    report_lines.append("4. 社保要求:")
    report_lines.append("   - 部分项目要求在深圳市连续缴纳社会保险")
    report_lines.append("   - 缴纳年限要求根据具体项目而定")
    report_lines.append("")
    report_lines.append("5. 其他要求:")
    report_lines.append("   - 年龄要求（部分项目）")
    report_lines.append("   - 婚姻状况要求（部分项目）")
    report_lines.append("   - 人才认定要求（人才住房项目）")
    report_lines.append("")
    
    # 添加申请流程
    report_lines.append("=" * 80)
    report_lines.append("三、申请流程建议")
    report_lines.append("=" * 80)
    report_lines.append("")
    report_lines.append("1. 查看详细公告:")
    report_lines.append("   - 仔细阅读目标项目的配租通告")
    report_lines.append("   - 了解具体的申请条件、房源信息、租金标准等")
    report_lines.append("")
    report_lines.append("2. 准备申请材料:")
    report_lines.append("   - 身份证、户口本")
    report_lines.append("   - 婚姻证明（如适用）")
    report_lines.append("   - 收入证明、财产证明")
    report_lines.append("   - 社保缴纳证明")
    report_lines.append("   - 无房证明")
    report_lines.append("   - 其他项目要求的材料")
    report_lines.append("")
    report_lines.append("3. 提交申请:")
    report_lines.append("   - 通过\"i深圳\"APP在线申请")
    report_lines.append("   - 或到指定地点提交纸质申请")
    report_lines.append("   - 注意申请截止时间")
    report_lines.append("")
    report_lines.append("4. 等待审核:")
    report_lines.append("   - 资格审核")
    report_lines.append("   - 公示审核结果")
    report_lines.append("   - 参加选房")
    report_lines.append("")
    report_lines.append("5. 签约入住:")
    report_lines.append("   - 选房成功后签订租赁合同")
    report_lines.append("   - 缴纳租金和押金")
    report_lines.append("   - 办理入住手续")
    report_lines.append("")
    
    # 添加重要提示
    report_lines.append("=" * 80)
    report_lines.append("四、重要提示")
    report_lines.append("=" * 80)
    report_lines.append("")
    report_lines.append("1. 本报告基于公开信息整理，具体申请条件、房源信息、申请时间等以官方公告为准。")
    report_lines.append("")
    report_lines.append("2. 建议通过以下官方渠道获取最新信息:")
    report_lines.append("   - 深圳市住房和建设局官网: https://zjj.sz.gov.cn")
    report_lines.append("   - \"i深圳\"APP住房保障服务模块")
    report_lines.append("   - \"深圳住房保障\"官方微信公众号")
    report_lines.append("   - 各区住房和建设局官网")
    report_lines.append("")
    report_lines.append("3. 申请保障性租赁住房不收取任何费用，谨防诈骗。")
    report_lines.append("")
    report_lines.append("4. 如有疑问，可拨打深圳市住房保障署咨询电话: 0755-12345")
    report_lines.append("")
    report_lines.append("=" * 80)
    report_lines.append("报告结束")
    report_lines.append("=" * 80)
    
    return "\n".join(report_lines)

def main():
    """主函数"""
    report = generate_detailed_report()
    print(report)
    
    # 保存报告
    filename = f"保障性租赁住房详细报告_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n报告已保存到: {filename}")

if __name__ == "__main__":
    main()
