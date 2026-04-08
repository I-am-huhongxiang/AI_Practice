"""
LLM信息提取模块 - 使用大模型提取房源关键信息
"""
import os
from typing import Dict, Optional
from openai import OpenAI
from dotenv import load_dotenv
import json


class LLMExtractor:
    """LLM信息提取器"""
    
    def __init__(self):
        """初始化LLM客户端"""
        load_dotenv()
        
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
        
        if not self.api_key:
            raise ValueError("❌ 未设置DEEPSEEK_API_KEY环境变量")
        
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
    
    def extract_housing_info(self, title: str, content: str) -> Optional[Dict]:
        """
        从公告内容中提取房源关键信息
        
        Args:
            title: 公告标题
            content: 公告内容
        
        Returns:
            提取的结构化信息
        """
        prompt = self._build_extraction_prompt(title, content)
        
        try:
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {
                        "role": "system",
                        "content": "你是一个专业的住房保障信息提取助手。请从政府公告中准确提取保障性租赁住房的关键信息，以JSON格式返回。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.1,  # 低温度保证稳定性
                max_tokens=2000
            )
            
            result_text = response.choices[0].message.content
            
            # 尝试解析JSON
            return self._parse_json_response(result_text)
            
        except Exception as e:
            print(f"❌ LLM提取失败: {str(e)}")
            return None
    
    def _build_extraction_prompt(self, title: str, content: str) -> str:
        """构建提取提示词"""
        return f"""
请从以下保障性租赁住房公告中提取关键信息，以JSON格式返回。

公告标题：
{title}

公告内容：
{content[:3000]}  # 限制长度避免超出token限制

请提取以下信息（如果公告中未提及某项，则填"未提及"）：
{{
    "房源名称": "项目/房源的具体名称",
    "位置": "房源所在区域和具体地址",
    "房源数量": "总套数或房间数",
    "租金价格": "租金标准或价格范围",
    "房源类型": "如：保障性租赁住房、人才住房、公租房等",
    "申请时间": "申请/认租的时间段",
    "申请资格": "申请条件或资格要求",
    "申请方式": "申请渠道和方式",
    "面向对象": "面向个人/企业/人才等",
    "其他重要信息": "其他需要注意的关键信息"
}}

请确保返回的是有效的JSON格式。
"""
    
    def _parse_json_response(self, response_text: str) -> Optional[Dict]:
        """解析LLM返回的JSON"""
        try:
            # 尝试直接解析
            return json.loads(response_text)
        except json.JSONDecodeError:
            # 尝试提取JSON代码块
            import re
            json_match = re.search(r'```json\s*(.*?)\s*```', response_text, re.DOTALL)
            if json_match:
                try:
                    return json.loads(json_match.group(1))
                except json.JSONDecodeError:
                    pass
            
            # 尝试提取花括号内容
            brace_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if brace_match:
                try:
                    return json.loads(brace_match.group())
                except json.JSONDecodeError:
                    pass
            
            print(f"❌ 无法解析JSON响应")
            return None
    
    def summarize_for_email(self, extracted_info: Dict, original_title: str, url: str) -> str:
        """
        生成邮件通知内容
        
        Args:
            extracted_info: 提取的信息
            original_title: 原始标题
            url: 公告链接
        
        Returns:
            格式化的邮件内容
        """
        if not extracted_info:
            return f"""
房源公告：{original_title}
详情链接：{url}
（信息提取失败，请查看原文）
"""
        
        summary = f"""
【房源名称】{extracted_info.get('房源名称', '未提及')}
【位置】{extracted_info.get('位置', '未提及')}
【房源数量】{extracted_info.get('房源数量', '未提及')}
【租金价格】{extracted_info.get('租金价格', '未提及')}
【房源类型】{extracted_info.get('房源类型', '未提及')}
【申请时间】{extracted_info.get('申请时间', '未提及')}
【申请资格】{extracted_info.get('申请资格', '未提及')}
【申请方式】{extracted_info.get('申请方式', '未提及')}
【面向对象】{extracted_info.get('面向对象', '未提及')}
【其他重要信息】{extracted_info.get('其他重要信息', '未提及')}

原文标题：{original_title}
详情链接：{url}
"""
        return summary


def main():
    """测试LLM提取功能"""
    try:
        extractor = LLMExtractor()
        
        # 测试数据
        test_title = "深圳市2024年第一批保障性租赁住房配租公告"
        test_content = """
        根据《深圳市保障性租赁住房建设管理办法》相关规定，现开展2024年第一批保障性租赁住房配租工作。
        
        一、房源情况
        本次配租房源位于南山区西丽街道，项目名称为"西丽人才安居小区"，共计500套。
        房源类型为一房一厅和两房一厅，建筑面积35-60平方米。
        
        二、租金标准
        租金按照市场租金的60%确定，约为25-35元/平方米·月。
        
        三、申请时间
        2024年1月15日至2024年1月25日
        
        四、申请条件
        1. 申请人具有深圳市户籍
        2. 家庭人均年收入不超过15万元
        3. 在深圳市无自有住房
        
        五、申请方式
        通过"i深圳"APP在线申请
        """
        
        result = extractor.extract_housing_info(test_title, test_content)
        
        if result:
            print("✅ 提取成功:")
            print(json.dumps(result, ensure_ascii=False, indent=2))
            
            # 测试邮件内容生成
            email_content = extractor.summarize_for_email(
                result, 
                test_title, 
                "https://example.com"
            )
            print("\n📧 邮件内容:")
            print(email_content)
        
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")


if __name__ == "__main__":
    main()
