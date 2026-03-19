# XAgent - 基于 LangGraph 的智能 Agent

XAgent 是一个使用 LangGraph 框架构建的智能 Agent，具有工具调用能力，可以执行计算、查询天气、搜索信息等任务。

## 功能特性

- 🤖 **智能对话**: 基于 LLM 的自然语言交互
- 🛠️ **工具调用**: 支持多种工具（计算器、天气查询、搜索等）
- 🔄 **状态管理**: 使用 LangGraph 进行复杂的状态流转
- 🎯 **灵活配置**: 支持 OpenAI、Anthropic 和 MiniMax 模型
- 💬 **交互模式**: 提供批量执行和交互式聊天两种模式
- 📊 **可观测性**: 集成 LangFuse 进行调用追踪和监控

## 环境要求

- Python 3.12+
- Conda

## 快速开始

### 1. 创建并激活 Conda 环境

```bash
# 创建环境
conda create -n xagent python=3.12 -y

# 激活环境
conda activate xagent
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

复制 `.env.example` 文件为 `.env`，并填入你的 API 密钥：

```bash
# 复制示例文件
copy .env.example .env
```

编辑 `.env` 文件，填入你的 API 密钥：

```env
# OpenAI API 配置
OPENAI_API_KEY=sk-your-actual-api-key-here

# Anthropic API 配置（可选）
ANTHROPIC_API_KEY=your-anthropic-api-key-here

# MiniMax API 配置
MINIMAX_API_KEY=your-minimax-api-key-here
MINIMAX_BASE_URL=https://api.minimax.chat/v1
MINIMAX_MODEL=abab6.5-chat

# LangFuse 配置（可选，用于追踪和监控）
LANGFUSE_PUBLIC_KEY=your-langfuse-public-key-here
LANGFUSE_SECRET_KEY=your-langfuse-secret-key-here
LANGFUSE_HOST=https://cloud.langfuse.com
```

**注意**: 
- 默认使用 MiniMax 模型，请确保已配置 `MINIMAX_API_KEY`
- 如果想使用其他模型，可以在代码中指定 `model_type` 参数
- MiniMax API Key 可以从 [MiniMax 官网](https://api.minimax.chat/) 获取
- LangFuse 是可选的，用于追踪和监控 Agent 调用。如果不需要追踪功能，可以不配置 LangFuse 相关环境变量

### 4. 运行项目

```bash
python main.py
```

## 项目结构

```
xagent/
├── main.py              # 主程序文件
├── tools/               # 工具模块目录
│   ├── __init__.py     # 工具包初始化文件
│   └── tools.py        # 工具函数定义（计算器、天气查询、搜索）
├── requirements.txt     # 项目依赖
├── .env.example        # 环境变量示例
├── .gitignore          # Git 忽略文件
└── README.md           # 项目说明文档
```

## 使用示例

### 基本使用

运行主程序会展示 4 个示例任务：

1. **计算任务**: "计算 25 * 4 + 10 的结果"
2. **天气查询**: "北京今天的天气怎么样？"
3. **搜索任务**: "搜索关于人工智能的信息"
4. **复杂任务**: "如果北京温度是 25°C，上海温度是 22°C，那么两个城市的平均温度是多少？"

### 交互式聊天

运行程序后，可以选择进入交互式聊天模式：

```bash
python main.py
# 在提示时输入 'y' 进入交互模式
```

在交互模式中，你可以：

- 输入任何问题与 Agent 对话
- Agent 会自动判断是否需要使用工具
- 输入 `quit`、`exit` 或 `退出` 来结束对话

### 自定义 Agent

你也可以在自己的代码中使用 XAgent：

```python
from main import XAgent

# 创建 Agent（使用 MiniMax 模型，默认）
agent = XAgent(model_type="minimax")

# 运行单个任务
response = agent.run("计算 100 * 5")
print(response)

# 或者使用 OpenAI 模型
agent = XAgent(model_type="openai")
response = agent.run("深圳今天的天气怎么样？")
print(response)

# 或者使用 Anthropic 模型
agent = XAgent(model_type="anthropic")
response = agent.run("搜索关于 LangGraph 的信息")
print(response)

# 自定义系统提示词
custom_prompt = "你是一个专业的数学助手，专注于解决数学问题。"
agent = XAgent(model_type="minimax", system_prompt=custom_prompt)
response = agent.run("帮我计算圆周率的前 10 位")
print(response)
```

### 使用 LangFuse 追踪

LangFuse 可以帮助你追踪和监控 Agent 的调用过程：

```python
from main import XAgent

# 创建 Agent 并启用 LangFuse 追踪
agent = XAgent(
    model_type="minimax",
    enable_langfuse=True,
    user_id="user_123"
)

# 运行任务（会自动记录到 LangFuse）
response = agent.run(
    "计算 100 * 5",
    session_id="session_456"
)
print(response)
```

**配置 LangFuse**:

1. 访问 [LangFuse 官网](https://langfuse.com/) 注册账号
2. 创建项目并获取 Public Key 和 Secret Key
3. 在 `.env` 文件中配置：
   ```env
   LANGFUSE_PUBLIC_KEY=your-public-key
   LANGFUSE_SECRET_KEY=your-secret-key
   LANGFUSE_HOST=https://cloud.langfuse.com
   ```
4. 如果使用自托管的 LangFuse，修改 `LANGFUSE_HOST` 为你的实例地址

**LangFuse 功能**:
- 📊 追踪每次 Agent 调用的输入输出
- 🔍 监控工具调用链路
- 📈 分析性能指标（延迟、Token 使用等）
- 🎯 评估 Agent 表现
- 🔗 关联用户和会话信息

**禁用 LangFuse**:
```python
# 如果不想使用 LangFuse 追踪
agent = XAgent(model_type="minimax", enable_langfuse=False)
```

## 可用工具

### 1. Calculator（计算器）

计算数学表达式：

```
用户: 计算 25 * 4 + 10 的结果
Agent: 计算结果: 110
```

### 2. Get Weather（天气查询）

查询指定城市的天气：

```
用户: 北京今天的天气怎么样？
Agent: 晴天，温度 25°C
```

### 3. Search（搜索）

搜索信息：

```
用户: 搜索关于人工智能的信息
Agent: 关于 '人工智能' 的搜索结果：这是一个模拟的搜索功能。
```

## 常用 Conda 命令

```bash
# 激活环境
conda activate xagent

# 退出环境
conda deactivate

# 查看已安装的包
conda list

# 安装新包
conda install package_name

# 删除环境
conda env remove -n xagent
```

## 技术栈

- **LangGraph**: 用于构建 Agent 的状态图和工作流
- **LangChain**: 提供核心的 LLM 集成和工具调用功能
- **OpenAI / Anthropic / MiniMax**: 提供大语言模型服务
- **LangFuse**: 用于调用追踪和监控
- **Python-dotenv**: 管理环境变量

## 支持的模型

### MiniMax（默认）
- **模型**: abab6.5-chat
- **特点**: 中文优化，性价比高
- **获取 API Key**: [MiniMax 官网](https://api.minimax.chat/)

### OpenAI
- **模型**: GPT-4o-mini
- **特点**: 通用性强，工具调用支持好
- **获取 API Key**: [OpenAI 官网](https://platform.openai.com/)

### Anthropic
- **模型**: Claude 3.5 Sonnet
- **特点**: 推理能力强，安全性高
- **获取 API Key**: [Anthropic 官网](https://console.anthropic.com/)

## 架构说明

XAgent 使用 LangGraph 构建了一个包含两个主要节点的状态图：

1. **Agent 节点**: 处理用户输入，决定是否需要调用工具
2. **Tools 节点**: 执行具体的工具调用

工作流程：
1. 用户输入 → Agent 节点
2. Agent 分析输入，决定是否需要工具
3. 如果需要工具 → Tools 节点 → 返回 Agent 节点
4. 如果不需要工具 → 直接返回结果

### LangFuse 集成

当启用 LangFuse 追踪时，Agent 的每次调用都会被记录到 LangFuse 平台：

- **Trace**: 记录一次完整的用户交互
- **Spans**: 记录 Agent 节点和 Tools 节点的执行过程
- **Metadata**: 记录用户 ID、会话 ID 等自定义信息

你可以在 LangFuse 平台上查看：
- 📊 调用链路的可视化展示
- 🔍 每个节点的输入输出
- 📈 性能指标（延迟、Token 使用）
- 🎯 工具调用的详细信息

## 注意事项

- 确保已正确配置 API 密钥
- 天气和搜索功能目前使用模拟数据，实际应用中可以替换为真实的 API
- 计算器功能使用 `eval()`，在生产环境中需要谨慎使用或替换为更安全的计算方法

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
