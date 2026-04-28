import json
from typing import Callable, Any, Awaitable
from langchain_core.runnables import Runnable
from langchain_core.runnables.config import RunnableConfig
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI

# --------------------------
# 核心：打印 request + handler 的中间件
# --------------------------
def print_request_handler_middleware(
    runnable: Runnable,
    config: RunnableConfig,
) -> Callable[[Any, RunnableConfig], Awaitable[Any] | Any]:
    """
    LangChain 中间件：打印 request（输入）和 handler（执行器）所有内容
    """
    # 获取原始 handler
    original_handler = runnable.invoke

    def middleware(inputs: Any, config: RunnableConfig, **kwargs) -> Any:
        """同步版本中间件"""
        print("=" * 80)
        print("📌 【LangChain 中间件触发】")
        print("=" * 80)

        # --------------------------
        # 1. 打印 request（输入数据）
        # --------------------------
        print("\n🔹 【request 完整内容】")
        print("类型:", type(inputs))
        try:
            # 美化打印
            print(json.dumps(inputs, indent=2, ensure_ascii=False, default=str))
        except:
            # 非 JSON 格式直接打印
            print(inputs)

        # --------------------------
        # 2. 打印 handler（当前执行的 Runnable/模型）
        # --------------------------
        print("\n🔹 【handler 完整内容】")
        print("handler 类型:", type(runnable))
        print("handler 完整信息:")
        print(runnable)  # 打印模型/组件所有参数
        print("\n" + "-" * 80)

        # 执行原始逻辑
        return original_handler(inputs, config, **kwargs)

    return middleware

# --------------------------
# 测试：使用中间件调用 LLM
# --------------------------
if __name__ == "__main__":
    # 1. 初始化模型（替换成你用的任何 LangChain 模型/链）
    from conn.llms import get_llm
    from deepagents import create_deep_agent
    llm = create_deep_agent(
        model=get_llm(),
    )

    # 2. 绑定中间件
    llm = llm.with_config(
        callbacks=[print_request_handler_middleware]
    )

    # 3. 发起请求 → 中间件自动打印 request + handler
    response = llm.invoke("你好，请简单介绍一下自己")

    # 输出最终结果
    print("\n✅ 最终响应：")
    print(response.content)