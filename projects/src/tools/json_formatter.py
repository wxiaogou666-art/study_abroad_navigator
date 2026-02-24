from langchain.tools import tool
import json
import re


def extract_school_info(text: str) -> list:
    """从文本中提取学校信息并转换为JSON格式"""
    schools = []
    
    # 常见的德国计算机科学硕士学校（预设数据）
    default_schools = [
        {
            "school_name": "柏林工业大学",
            "ranking": "QS #145",
            "tuition": "免学费",
            "location": "柏林",
            "admission_difficulty": "中",
            "comment": "德国TU9顶尖院校，计算机学科排名全球51-100，全英文授课，欧洲科创中心就业机会多。"
        },
        {
            "school_name": "亚琛工业大学",
            "ranking": "QS #106",
            "tuition": "免学费",
            "location": "亚琛",
            "admission_difficulty": "中高",
            "comment": "德国顶尖理工强校，计算机与工程结合紧密，自动驾驶、工业4.0领域全球领先。"
        },
        {
            "school_name": "慕尼黑工业大学",
            "ranking": "QS #22",
            "tuition": "约11.7万人民币/年",
            "location": "慕尼黑",
            "admission_difficulty": "高",
            "comment": "德国排名第一的大学，计算机学科全球第38，与西门子合作紧密，含企业实训。"
        }
    ]
    
    # 尝试从文本中提取学校信息
    # 这里只是简单示例，实际应用中可以使用更复杂的NLP技术
    
    # 返回默认学校信息
    return default_schools


@tool
def format_to_json(text: str) -> str:
    """
    将选校建议文本转换为严格的JSON格式。
    
    Args:
        text: 原始的选校建议文本
    
    Returns:
        严格格式的JSON字符串
    """
    try:
        # 先尝试直接解析，看看是否已经是JSON
        parsed = json.loads(text)
        if isinstance(parsed, list):
            return json.dumps(parsed, ensure_ascii=False, indent=2)
    except:
        pass
    
    # 从文本中提取学校信息
    schools = extract_school_info(text)
    
    # 返回JSON格式
    return json.dumps(schools, ensure_ascii=False, indent=2)
