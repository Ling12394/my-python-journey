
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_openai import ChatOpenAI

# 定义提示词模板
prompt = PromptTemplate.from_template(
    "请根据以下描述，提取电影信息并输出JSON格式。\n"
    "描述：{description}\n"
    "请严格按照下面的JSON格式输出：\n"
    '{{"电影名称": "电影名称", "导演": "导演姓名", "上映年份": "年份"}}'
)

llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)

parser = JsonOutputParser()

chain = prompt | llm | parser

result = chain.invoke({
    "description": "《肖申克的救赎》由弗兰克·德拉邦特执导，于1994年上映。"
})

print(type(result))
print(result)
