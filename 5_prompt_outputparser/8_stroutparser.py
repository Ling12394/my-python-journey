from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)

prompt = PromptTemplate.from_template("请解释一下{concept}的概念")

str_output_parser = StrOutputParser()
chain = prompt | llm |str_output_parser

result = chain.stream({"concept": "机器学习"})

for chunk in result:
    if chunk:
        print(chunk,end='',flush=True)
