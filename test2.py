import datetime
import langchain
from langchain_openai import ChatOpenAI
from deepagents import create_deep_agent
from langchain_core.messages import BaseMessage  # 导入基础消息类

from conn.llms import get_llm

# 1. 开启底层 Debug
langchain.debug = True


def get_current_time() -> str:
    """获取当前系统真实的日期和时间的工具。"""
    current_time = datetime.datetime.now()
    return current_time.strftime("%Y-%m-%d %H:%M:%S")


# 2. 初始化
agent = create_deep_agent(
    model=get_llm(),
    tools=[get_current_time],
    system_prompt="你是一个极简助手。"
)


# 3. 健壮的追踪逻辑
def run_and_trace_agent(query: str):
    print(f"\n========== 🚀 启动 Agent (状态机追踪) ==========\n")
    inputs = {"messages": [{"role": "user", "content": query}]}

    # 捕获状态机流转
    for step in agent.stream(inputs, stream_mode="updates"):
        for node_name, state_update in step.items():
            print(f"\n👉 [节点执行完毕]: {node_name}")

            # 获取更新内容
            update_content = state_update.get("messages", [])

            # 如果是列表，我们需要遍历处理
            if isinstance(update_content, list):
                for item in update_content:
                    # 【关键修复】：只处理真正的 Message 对象
                    if isinstance(item, BaseMessage):
                        print_message_detail(item)
                    else:
                        # 打印那些触发你报错的非 Message 对象（如 Overwrite）
                        print(f"   ⚠️  [非消息对象更新]: 类型={type(item).__name__}, 内容={item}")
            # 如果是单条消息
            elif isinstance(update_content, BaseMessage):
                print_message_detail(update_content)


def print_message_detail(msg):
    """专门负责美化打印 Message 对象的函数"""
    role = getattr(msg, 'type', 'unknown')
    print(f"   [{role.upper()}]:")

    if msg.content:
        print(f"      📝 内容: {msg.content}")

    if hasattr(msg, "tool_calls") and msg.tool_calls:
        for tc in msg.tool_calls:
            print(f"      🛠️  调用工具: {tc['name']}({tc['args']})")

    if role == "tool":
        print(f"      ✅ 工具回传: {msg.content}")


if __name__ == "__main__":
    run_and_trace_agent("现在几点了？")