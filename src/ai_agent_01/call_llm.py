from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
load_dotenv()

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

def call_local_ChatOpenAI_invoke():
    llm = ChatOpenAI(
        model=os.getenv("DOUBAO_MODEL"),
        base_url="https://ark.cn-beijing.volces.com/api/v3",
        api_key=os.getenv("ARK_API_KEY"),
        streaming=True,
    )

    response = llm.invoke("What's your name?")
    print(response.content)


def call_local_ChatOpenAI_stream():
    llm = ChatOpenAI(
        model=os.getenv("DOUBAO_MODEL"),
        base_url="https://ark.cn-beijing.volces.com/api/v3",
        api_key=os.getenv("ARK_API_KEY"),
        streaming=True,
    )

    response = llm.stream("What's your name?")
    for chunk in response:
        print(chunk.content, end="", flush=True)
        
# Just for testing the call_local_ChatOpenAI_stream function
# if __name__ == "__main__":
#     call_local_ChatOpenAI_stream()