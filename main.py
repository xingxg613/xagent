"""
XAgent - 基于 LangGraph 的智能 Agent

这个示例展示如何使用 LangGraph 的预构建 create_react_agent 创建一个具有工具调用能力的 Agent。
"""

from langgraph.prebuilt import create_react_agent
from agent.model import get_model

# 导入工具模块
from agent.tools import tools


# 创建 Agent 类
class XAgent:
    """XAgent - 基于 LangGraph 的智能 Agent"""
    
    def __init__(self, model_name: str = "minimax"):
        self.llm = get_model(model_name)
        # 使用预构建的 create_react_agent
        self.agent = create_react_agent(
            model=self.llm,
            tools=tools
        )
    

    def run(self, user_input: str):
        result = self.agent.invoke({
            "messages": [("human", user_input)]
        })
        # 获取最终响应
        final_message = result["messages"][-1]
        return final_message.content


# 主函数
def main():
    """主函数"""
    # 创建 Agent（使用 MiniMax 模型）
    agent = XAgent(model_name="minimax")
    response = agent.run("计算 123 * 456，然后搜索 Python 教程")
    print(response)


if __name__ == "__main__":
    main()
