import asyncio
import os

from langchain.agents import create_agent
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

from file_tools import list_files, write_file, read_file
from planning_middle import PlanningMiddleware


def get_llm():
    llm=ChatOpenAI(
        model="Qwen/Qwen3.5-27B",
        base_url="https://api.siliconflow.cn/v1",
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0.1,
    )
    return llm
# agent=create_agent(
agent=create_deep_agent(
    model=get_llm(),
    tools=[list_files,write_file,read_file],
    system_prompt="你是一个助手",
    middleware=[PlanningMiddleware()],
    backend=FilesystemBackend(root_dir=r"E:\study\all_agent_study\all_agent_study\general_agent\data",virtual_mode=True)

)
async def run_agent():
    contents=["列出所有文件",
             "写一个笑话,放入joker.txt文件中",
             "查看joker.txt文件内容"]
    for content in contents:
        async for chunk in agent.astream({"messages":[HumanMessage(content=content)]}):
            print(chunk)
async def run_agent2():
    async for chunk in agent.astream({"messages":[HumanMessage(content="帮我查看我的data文件夹内有没有hhh1231344.txt文件如果没有就给我新建并写入'hello deep agent'")]}):
        print(chunk)

async def run_agent3():
    async for chunk in agent.astream({"messages":[HumanMessage(content="帮我查看我的文件夹(data)里有什么文件")]}):
        print(chunk)


if __name__ == '__main__':
    asyncio.run(run_agent3())

