"""
模型管理模块
"""

from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


def get_model(model_name: str = "minimax"):
    """
    创建 LLM 实例
    
    Args:
        model_name: 模型类型，"openai"、"anthropic" 或 "minimax"
    
    Returns:
        LLM 实例
    """
    if model_name == "minimax":
        api_key = os.getenv("MINIMAX_API_KEY")
        if not api_key:
            raise ValueError("请设置 MINIMAX_API_KEY 环境变量")
        base_url = os.getenv("MINIMAX_BASE_URL", "https://api.minimax.chat/v1")
        model = os.getenv("MINIMAX_MODEL", "abab6.5-chat")
        return ChatOpenAI(
            model=model,
            temperature=0,
            api_key=api_key,
            base_url=base_url
        )
    else:
        raise ValueError(f"不支持的模型类型: {model_name}")
