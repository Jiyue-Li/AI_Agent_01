from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
from ai_agent_01.prompt import prompt
load_dotenv()

llm = ChatOpenAI(
    model=os.getenv("DOUBAO_MODEL"),
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=os.getenv("ARK_API_KEY"),
    streaming=True,
)

# call local LLM
def call_local_llm_invoke():
    llm = ChatOllama(model="deepseek-r1:1.5b")
    response = llm.invoke("What's your name?")
    print(response.content)

# call local LLM stream
def call_local_llm_stream():
    llm = ChatOllama(model="deepseek-r1:1.5b")
    response = llm.stream("What's your name?")
    for chunk in response:
  
        print(chunk.content, end="", flush=True)

def call_remote_ChatOpenAI_invoke():
    response = llm.invoke("What's your name?")
    print(response.content)


def call_remote_ChatOpenAI_stream():
    response = llm.stream("What's your name?")
    for chunk in response:
        print(chunk.content, end="", flush=True)


# 链式调用大模型
def call_chain_stream():
    chain = prompt | llm
    print(prompt)
    print("+"*50)
    response = chain.stream({"user_input": "请问你是谁？"})
    for chunk in response:
        print(chunk.content, end="", flush=True)
    print()