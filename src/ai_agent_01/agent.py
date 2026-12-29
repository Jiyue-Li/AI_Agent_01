from ai_agent_01.prompt import prompt
from ai_agent_01.call_llm import llm
from ai_agent_01.tools.calculate import add, divide, multiply, subtract

tools = [add, subtract, multiply, divide]
tools_by_name = {t.name: t for t in tools}
llm_with_tools = llm.bind_tools(tools)


def run_agent(user_input: str, max_steps: int = 10) -> str:
    messages = prompt.format_messages(user_input=user_input)

    for _ in range(max_steps):
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        # 模型不再请求工具，说明已给出最终回答
        if not response.tool_calls:
            return response.content

        # 执行模型请求的工具，并把结果（ToolMessage）放回对话
        for tool_call in response.tool_calls:
            result = tools_by_name[tool_call["name"]].invoke(tool_call)
            print(f"[工具] {tool_call['name']}({tool_call['args']}) = {result.content}")
            messages.append(result)

    raise RuntimeError(f"超过最大步数 {max_steps}，仍未得到最终回答")


if __name__ == "__main__":
    print(run_agent("计算100+100*2"))
