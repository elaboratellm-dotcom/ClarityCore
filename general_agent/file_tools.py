import asyncio
import os
from pathlib import Path

from langchain_core.tools import tool


dir_path=Path(__file__).parent/"data"

# 动态获取当前文件所在目录下的 data 文件夹
DATA_DIR = Path(__file__).parent.absolute() / "data"
# 确保文件夹存在
DATA_DIR.mkdir(exist_ok=True)


def safe_path(file_path: str) -> Path:
    """安全路径转换：防止模型传入绝对路径导致脱离根目录"""
    # 移除模型可能添加的领先斜杠 (例如 /data/test.txt -> data/test.txt)
    clean_path = file_path.lstrip("./").lstrip("/")
    # 如果模型传入了包含 'data/' 的路径，我们也处理掉它
    if clean_path.startswith("data/"):
        clean_path = clean_path[5:]

    return DATA_DIR / clean_path
@tool
async def list_files(director:str):
    """列出所有的文件"""
    import os
    files=os.listdir(director)
    return f"已列出{director}下所有的文件:{files}"


@tool
async def write_file(file_path:str,content:str):
    """写入内容到文件。
    :param file_path: 文件名或相对路径 (例如: test.txt)
    :param content: 写入的内容
    """
    path = safe_path(file_path)
    # 确保父级目录存在
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "a", encoding="utf-8") as f:
        f.write(content)
    return f"成功写入到: {path.name}"

@tool
async def read_file(file_path:str):
    """读取文件(file_path)中的内容"""
    path=dir_path/file_path
    with open(path,"r",encoding="utf-8") as f:
        content=f.read()
    return f"已读取文件: {file_path}\n内容:\n{content}"


if __name__ == '__main__':
    print(dir_path)
