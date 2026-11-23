from typing import Any, Callable


def call_llm(prompt: str, model:str = "deepseek-chat", temperature: float = 0.7, *, stream: bool = False) -> str:
    return f"[{model}] {prompt} (t={temperature}, stream={stream})"

print(call_llm("你好"))
print(call_llm("你好", temperature=0.2))
print(call_llm(temperature=0.1, prompt="反过来传也行"))
print(call_llm("你好", stream=True))

# def bad(items=[]):
#     items.append(1)
#     return items
#
# print(bad())
# print(bad())
# print(bad())

# def bad2(items=[]):
#     items.append(1)
#     return items
# print("一次", bad2(), bad2(), bad2())

# def good(items=None):
#     items = items or []
#     items.append(1)
#     return items
# print(good(), good(), good())
#
# def total(*count:int) -> int:
#     return sum(count)
# print(total(10), total(10, 20, 30))

# def call_tool(name:str, **params:Any) -> str:
#     return f"[{name}] {params}"
# print(call_tool("tool1", a=1, b=2))
# print(call_tool("tool2", c=3, d=4))

def search(query: str, tok_n: int = 100, timeout: float = 5.0) -> str:
    return f"搜索 {query}，返回 {tok_n} 个结果，超时时间 {timeout} 秒"

print(search("你好"))
print(search("你好", timeout=10.0))


# 注意，eval 函数存在安全风险，仅用于简单计算，不建议在生产环境中使用
def calc(e:str) -> str:
    return f"计算 {eval(e)}"
print(calc("1+2"))
print(calc("1+2*3"))

TOOLS:dict[str, Callable[..., str]] = {
    "search": search,
    "calc": calc,
}

def log_calls(fn):
    def wrapper(*args, **kwargs):
        print(f"调用 {fn.__name__}，参数 {args}，{kwargs}")
        return fn(*args, **kwargs)
    return wrapper


@log_calls
def dispatch(name:str, arg:dict[str, Any]) -> str:
    fn = TOOLS.get(name)
    if fn is None:
        return f"工具 {name} 不存在"
    print(f"调用工具 {name}，参数 {arg}")
    try:
        result = fn(**arg)
    except Exception as e:
        return f"工具 {name} 执行出错: {e}"
    print(f"工具 {name} 执行结果 {result}")
    return result

# print(dispatch("search", {"query": "你好rr1"}))
# print(dispatch("calc", {"e": "1+2"}))
# print(dispatch("calc", {"e": "1+2*3"}))

def append_msg(msg: str, history: list = []) -> list:
    history.append(msg)
    return history
print(append_msg("你好"))
print(append_msg("你好"))
print(append_msg("你好"))
