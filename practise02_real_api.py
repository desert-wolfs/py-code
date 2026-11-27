import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

# ---------------------------------------------------------------
# 1. 工具的「说明书」——模型只认这段 JSON Schema，不认你的 Python 函数
#    description 写得越清楚，模型选得越准；这是 Day 25 的核心话题
# ---------------------------------------------------------------
tools = [
    {
        "type": "function",
        "function": {
            "name": "search",
            "description": "搜索内部资料库，返回匹配的条目。适合查定义、找文档。",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "搜索关键词"},
                    "top_k": {"type": "integer", "description": "返回条数，默认 3"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calc",
            "description": "计算四则运算表达式，用于任何需要算数的场景。",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "如 1+2*3"},
                },
                "required": ["expression"],
            },
        },
    },
]

def search(query:str, top_k:int = 3) -> str:
    return f"搜索关键词: {query}, 返回条数: {top_k}"

def calc(expression:str) -> str:
    return f"计算表达式: {expression}"

TOOLS={"search":search, "calc": calc}

question = "帮我搜一下 MCP 协议，要 5 条"
print(f"用户：{question}\n")

resp = client.chat.completions.create(
    model="deepseek-flash",
    messages=[{"role": "user", "content": question}],
    tools=tools,
)

msg = resp.choices[0].message
print(msg)
