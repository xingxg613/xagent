"""
工具模块 - 定义 Agent 可用的所有工具
"""

from langchain_core.tools import tool


@tool
def calculator(expression: str) -> str:
    """
    计算数学表达式
    
    Args:
        expression: 数学表达式，例如 "2 + 3 * 4"
    
    Returns:
        计算结果
    """
    try:
        result = eval(expression)
        return f"计算结果: {result}"
    except Exception as e:
        return f"计算错误: {str(e)}"


@tool
def get_weather(city: str) -> str:
    """
    获取指定城市的天气信息（模拟）
    
    Args:
        city: 城市名称
    
    Returns:
        天气信息
    """
    # 这里是模拟数据，实际应用中可以调用真实的天气 API
    weather_data = {
        "北京": "晴天，温度 25°C",
        "上海": "多云，温度 22°C",
        "广州": "小雨，温度 28°C",
        "深圳": "晴天，温度 26°C",
    }
    return weather_data.get(city, f"抱歉，没有 {city} 的天气信息")


@tool
def search(query: str) -> str:
    """
    搜索信息（模拟）
    
    Args:
        query: 搜索关键词
    
    Returns:
        搜索结果
    """
    # 这里是模拟数据，实际应用中可以调用真实的搜索 API
    return f"关于 '{query}' 的搜索结果：这是一个模拟的搜索功能。"


# 创建工具列表
tools = [calculator, get_weather, search]
