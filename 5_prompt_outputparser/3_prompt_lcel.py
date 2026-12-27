from langchain_core.prompts import PromptTemplate
import os
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)


prompt_template = PromptTemplate.from_template(
    "假设你是一个{expert}，请用通俗的语言解释这段代码的作用：{content}"
)

chain = prompt_template | llm

result = chain.stream(input={"expert": "Python 工程师", "content": "for i in range(3): print(i)"})

for chunk in result:
    if chunk.content:
        print(chunk.content,end="",flush=True)




