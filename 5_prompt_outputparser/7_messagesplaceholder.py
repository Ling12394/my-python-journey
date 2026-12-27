from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import os
from langchain_openai import ChatOpenAI

chat_prompt_template = ChatPromptTemplate.from_messages([
    ("system", "假设你是一个电商平台的客服助手"),
    MessagesPlaceholder("history"),
    ("human", "我刚才反馈了什么问题？"),
])

llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)

chain = chat_prompt_template | llm

chat_history = [
    ("human", "我上周买的耳机，左耳没有声音。"),
    ("ai", "非常抱歉给您带来不便，请问您是否已经尝试过重新配对或更换设备测试？")
]
result = chain.invoke(input={"history": chat_history})

print(result.content)