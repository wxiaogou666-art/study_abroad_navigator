from langchain.tools import tool
from langchain.tools import ToolRuntime
from coze_coding_dev_sdk import SearchClient
from coze_coding_utils.runtime_ctx.context import new_context


@tool
def search_school_info(query: str, runtime: ToolRuntime = None) -> str:
    """
    搜索留学学校和专业信息。
    
    Args:
        query: 搜索关键词，例如 "美国 计算机科学 研究生 排名" 或 "英国 金融 硕士项目"
        runtime: Tool runtime context
    
    Returns:
        搜索结果的文本摘要，包括学校名称、专业、项目信息等
    """
    ctx = runtime.context if runtime else new_context(method="search.web")
    
    try:
        client = SearchClient(ctx=ctx)
        
        # 使用 web_search_with_summary 获取带 AI 摘要的搜索结果
        response = client.web_search_with_summary(
            query=query,
            count=10
        )
        
        # 构建返回结果
        result_parts = []
        
        # 如果有 AI 摘要，优先使用
        if response.summary:
            result_parts.append(f"【搜索摘要】\n{response.summary}\n")
        
        # 添加详细的搜索结果
        if response.web_items:
            result_parts.append(f"【搜索结果】找到 {len(response.web_items)} 个相关结果:\n")
            
            for idx, item in enumerate(response.web_items, 1):
                result_parts.append(f"\n{idx}. {item.title}")
                result_parts.append(f"   来源: {item.site_name}")
                result_parts.append(f"   链接: {item.url}")
                
                # 使用摘要或摘要片段
                if item.summary:
                    result_parts.append(f"   摘要: {item.summary[:200]}")
                elif item.snippet:
                    result_parts.append(f"   摘要: {item.snippet[:200]}")
                
                # 添加权威性信息
                if item.auth_info_des:
                    result_parts.append(f"   权威性: {item.auth_info_des}")
        
        return "\n".join(result_parts)
        
    except Exception as e:
        return f"搜索失败: {str(e)}"
