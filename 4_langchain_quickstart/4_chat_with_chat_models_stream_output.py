import os
from langchain_core.messages import SystemMessage, HumanMessage

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
    streaming = True
)

messages = [
    SystemMessage(content="你是一个提示词专家"),
    HumanMessage(content='你是谁')
]

result = llm.stream(messages)

print(result)
for chunk in result:
    print(chunk.content,end='',flush=True)