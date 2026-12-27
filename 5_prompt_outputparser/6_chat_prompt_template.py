import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

chat_prompt_template = ChatPromptTemplate.from_messages([
    ("system", "假设你是一个{expert}专家"),
    ("human", "什么是{user_input}")
])


llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)

chain = chat_prompt_template | llm

result = chain.stream(input={"expert": "AI", "user_input": "Langgraph"})

for chunk in result:
    # print(type(chunk))
    if chunk.content:
        print(chunk.content,end='',flush=True)