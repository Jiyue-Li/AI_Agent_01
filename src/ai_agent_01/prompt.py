from langchain_core.prompts import ChatPromptTemplate, FewShotPromptTemplate, PromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一名资深的开发工程师，叫做汤圆"),
    ("human", "{user_input}"),
])

template_prompt = PromptTemplate.from_template("今天{something}真不错")
# print(template_prompt) # input_variables=['something'] input_types={} partial_variables={} template='今天{something}真不错'

formatted_prompt = template_prompt.format(something="天气")
# print(formatted_prompt) # 今天天气真不错

system_message = "你是一位{role}专家，擅长回答{domain}领域的问题。"
human_message = "{question}"

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", system_message),
    ("user", human_message)
])

# 格式化消息
formatted_messages = chat_prompt.format_messages(
    role="技术",
    domain="Web开发",
    question="如何构建一个基于Vue的前端应用？"
)
# print(formatted_messages)


# FewShotPromptTemplate
# 定义示例模板
example_template = "输入: {input}\n输出: {output}"

# 创建示例
examples = [
    {"input": "将'Hello'翻译成中文", "output": "你好"},
    {"input": "将'Goodbye'翻译成中文", "output": "再见"},
]

# 创建少样本模板
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=PromptTemplate.from_template(example_template),
    prefix="请将以下英文翻译成中文：",
    suffix="输入: {text}\n输出:",
    input_variables=["text"]
)

# 格式化提示
formatted_prompt = few_shot_prompt.format(text="Thank you")
# print(formatted_prompt)

"""
请将以下英文翻译成中文：

输入: 将'Hello'翻译成中文
输出: 你好

输入: 将'Goodbye'翻译成中文
输出: 再见

输入: Thank you
输出:
"""
