"""
XAgent - 基于 LangGraph 的智能 Agent

这个示例展示如何使用 LangGraph 创建一个具有工具调用能力的 Agent。
"""

from typing import TypedDict, Annotated, Sequence
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langfuse.langchain import CallbackHandler
import operator
import os
from dotenv import load_dotenv

# 导入工具模块
from tools import tools

# 加载环境变量
load_dotenv()

# 定义 Agent 的状态
class AgentState(TypedDict):
    """Agent 的状态定义"""
    messages: Annotated[Sequence[BaseMessage], operator.add]


# 创建 LLM
def create_llm(model_type: str = "minimax"):
    """
    创建 LLM 实例
    
    Args:
        model_type: 模型类型，"openai"、"anthropic" 或 "minimax"
    
    Returns:
        LLM 实例
    """
    if model_type == "minimax":
        api_key = os.getenv("MINIMAX_API_KEY")
        if not api_key:
            raise ValueError("请设置 MINIMAX_API_KEY 环境变量")
        base_url = os.getenv("MINIMAX_BASE_URL", "https://api.minimax.chat/v1")
        model_name = os.getenv("MINIMAX_MODEL", "abab6.5-chat")
        return ChatOpenAI(
            model=model_name,
            temperature=0,
            api_key=api_key,
            base_url=base_url
        )
    else:
        raise ValueError(f"不支持的模型类型: {model_type}")


# 创建 Agent 节点
def create_agent_node(llm, tools, system_prompt: str):
    """
    创建 Agent 节点
    
    Args:
        llm: LLM 实例
        tools: 工具列表
        system_prompt: 系统提示词
    
    Returns:
        Agent 节点函数
    """
    llm_with_tools = llm.bind_tools(tools)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
    ])
    
    def agent_node(state: AgentState):
        messages = prompt.invoke(state)
        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}
    
    return agent_node


# 判断是否继续使用工具
def should_continue(state: AgentState):
    """
    判断是否需要继续调用工具
    
    Args:
        state: Agent 状态
    
    Returns:
        下一个节点的名称
    """
    messages = state["messages"]
    last_message = messages[-1]
    
    # 如果最后一条消息包含工具调用，则继续调用工具
    if last_message.tool_calls:
        return "tools"
    
    # 否则结束
    return END


# 创建 LangGraph
def create_agent_graph(llm, tools, system_prompt: str):
    """
    创建 Agent 图
    
    Args:
        llm: LLM 实例
        tools: 工具列表
        system_prompt: 系统提示词
    
    Returns:
        编译后的图
    """
    # 创建状态图
    workflow = StateGraph(AgentState)
    
    # 添加节点
    agent_node = create_agent_node(llm, tools, system_prompt)
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", ToolNode(tools))
    
    # 设置入口点
    workflow.set_entry_point("agent")
    
    # 添加边
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "tools": "tools",
            END: END
        }
    )
    workflow.add_edge("tools", "agent")
    
    # 编译图
    return workflow.compile()


# 创建 Agent 类
class XAgent:
    """XAgent - 基于 LangGraph 的智能 Agent"""
    
    def __init__(self, model_type: str = "openai", system_prompt: str = None, 
                 enable_langfuse: bool = True, user_id: str = None):
        """
        初始化 Agent
        
        Args:
            model_type: 模型类型，"openai"、"anthropic" 或 "minimax"
            system_prompt: 系统提示词
            enable_langfuse: 是否启用 LangFuse 追踪
            user_id: 用户 ID（用于 LangFuse）
        """
        self.llm = create_llm(model_type)
        self.tools = tools
        self.enable_langfuse = enable_langfuse
        self.user_id = user_id
        
        if system_prompt is None:
            system_prompt = """你是一个智能助手，可以使用各种工具来帮助用户完成任务。
            可用的工具包括：
            - calculator: 计算数学表达式
            - get_weather: 获取天气信息
            - search: 搜索信息
            
            请根据用户的问题，选择合适的工具来完成任务。如果不需要使用工具，直接回答用户的问题。"""
        
        self.graph = create_agent_graph(self.llm, self.tools, system_prompt)
    
    def run(self, user_input: str, verbose: bool = True, session_id: str = None):
        """
        运行 Agent
        
        Args:
            user_input: 用户输入
            verbose: 是否显示详细过程
            session_id: 会话 ID（用于 LangFuse）
        
        Returns:
            Agent 的响应
        """
        if verbose:
            print(f"\n{'='*60}")
            print(f"用户输入: {user_input}")
            print(f"{'='*60}\n")
        
        # 创建初始状态
        initial_state = {
            "messages": [HumanMessage(content=user_input)]
        }
        
        # 配置 LangFuse 追踪
        config = {}
        if self.enable_langfuse:
            langfuse_handler = CallbackHandler()
            if langfuse_handler:
                config["callbacks"] = [langfuse_handler]
                if verbose:
                    print("LangFuse 追踪已启用\n")
        
        # 运行图
        result = self.graph.invoke(initial_state, config=config)
        
        # 获取最终响应
        final_message = result["messages"][-1]
        
        if verbose:
            print(f"\n{'='*60}")
            print(f"Agent 响应: {final_message.content}")
            print(f"{'='*60}\n")
        
        return final_message.content
    
    def chat(self):
        """
        交互式聊天模式
        """
        print("\n" + "="*60)
        print("欢迎使用 XAgent！输入 'quit' 或 'exit' 退出")
        print("="*60 + "\n")
        
        while True:
            user_input = input("你: ")
            
            if user_input.lower() in ['quit', 'exit', '退出']:
                print("\n再见！")
                break
            
            if not user_input.strip():
                continue
            
            try:
                response = self.run(user_input)
                print(f"\nAgent: {response}\n")
            except Exception as e:
                print(f"\n错误: {str(e)}\n")


# 主函数
def main():
    """主函数"""
    # 创建 Agent（使用 MiniMax 模型）
    agent = XAgent(model_type="minimax")
    agent.run("北京今天的天气怎么样？")
   

if __name__ == "__main__":
    main()
