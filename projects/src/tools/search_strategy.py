from langchain.tools import tool, ToolRuntime
from coze_coding_utils.runtime_ctx.context import new_context
from typing import Tuple


# 区域映射表
REGION_MAPPING = {
    "欧陆": ["Germany", "Switzerland", "Netherlands", "France"],
    "欧洲": ["Germany", "Switzerland", "Netherlands", "France"],
    "Continental Europe": ["Germany", "Switzerland", "Netherlands", "France"],
    "亚洲": ["Singapore", "Hong Kong", "Japan"],
    "Asia": ["Singapore", "Hong Kong", "Japan"],
    "北欧": ["Sweden", "Denmark", "Finland"],
    "Nordic": ["Sweden", "Denmark", "Finland"],
    "北美": ["USA", "Canada"],
    "North America": ["USA", "Canada"]
}

# 中文专业到英文的映射
MAJOR_MAPPING = {
    "计算机": "Computer Science",
    "计算机科学": "Computer Science",
    "CS": "Computer Science",
    "机械工程": "Mechanical Engineering",
    "电子工程": "Electrical Engineering",
    "电气工程": "Electrical Engineering",
    "金融": "Finance",
    "经济学": "Economics",
    "传媒": "Media and Communication",
    "传播学": "Media and Communication",
    "设计": "Design",
    "艺术": "Art",
    "法律": "Law",
    "医学": "Medicine",
    "生物": "Biology",
    "化学": "Chemistry",
    "物理": "Physics",
    "数学": "Mathematics",
    "心理学": "Psychology",
    "社会学": "Sociology",
    "政治学": "Political Science",
    "国际关系": "International Relations",
    "工商管理": "Business Administration",
    "MBA": "Business Administration",
    "市场营销": "Marketing",
    "会计": "Accounting",
    "数据科学": "Data Science",
    "人工智能": "Artificial Intelligence",
    "AI": "Artificial Intelligence",
    "机器学习": "Machine Learning",
    "软件工程": "Software Engineering"
}


def parse_region(region: str) -> list:
    """
    解析区域，将模糊区域转换为具体国家列表
    
    Args:
        region: 用户输入的区域
        
    Returns:
        具体国家列表（英文）
    """
    # 去除空格
    region_clean = region.strip()
    
    # 检查是否在映射表中
    for key, countries in REGION_MAPPING.items():
        if key in region_clean or region_clean in key:
            return countries
    
    # 如果不在映射表中，返回原输入
    return [region]


def translate_major(major: str) -> str:
    """
    将中文专业翻译为英文
    
    Args:
        major: 中文专业名称
        
    Returns:
        英文专业名称
    """
    # 去除空格
    major_clean = major.strip()
    
    # 检查是否在映射表中
    for key, english in MAJOR_MAPPING.items():
        if key in major_clean or major_clean in key:
            return english
    
    # 如果不在映射表中，返回原输入
    return major


def generate_search_query(major: str, region: str) -> str:
    """
    生成优化的搜索查询词
    
    Args:
        major: 专业
        region: 区域
        
    Returns:
        优化的英文搜索查询词
    """
    # 解析区域
    countries = parse_region(region)
    
    # 翻译专业
    english_major = translate_major(major)
    
    # 生成查询词
    if len(countries) == 1:
        # 单个国家
        query = f"Top {english_major} Master programs in {countries[0]} ranking tuition"
    else:
        # 多个国家
        countries_str = " ".join(countries)
        query = f"Top {english_major} Master programs in {countries_str} ranking tuition admission"
    
    return query


@tool
def optimize_search_query(major: str, region: str, runtime: ToolRuntime = None) -> str:
    """
    优化留学搜索查询词，将模糊区域转换为具体国家并生成英文搜索词。
    
    Args:
        major: 专业名称（中文或英文）
        region: 目标区域（如：欧陆、亚洲、北欧、北美、或具体国家）
        runtime: Tool runtime context
    
    Returns:
        优化后的英文搜索查询词
    """
    query = generate_search_query(major, region)
    return query


@tool
def get_region_countries(region: str, runtime: ToolRuntime = None) -> str:
    """
    获取区域对应的具体国家列表。
    
    Args:
        region: 目标区域（如：欧陆、亚洲、北欧、北美）
        runtime: Tool runtime context
    
    Returns:
        国家列表的字符串表示
    """
    countries = parse_region(region)
    return ", ".join(countries)
