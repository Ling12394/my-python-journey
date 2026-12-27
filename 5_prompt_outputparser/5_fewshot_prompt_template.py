import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate

# 1. 定义示例
examples = [
    {"input": "这家餐厅的服务态度特别好，菜也很好吃。", "output": "正面"},
    {"input": "等了半个小时还没上菜，太失望了。", "output": "负面"},
    {"input": "味道还行，价格也一般。", "output": "中性"}
]

# 2. 定义示例格式化模板
example_prompt = PromptTemplate.from_template(
    template="评论：{input}\n情感：{output}"
)


few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    prefix="请根据以下示例，判断用户评论的情感倾向，只需要说答案。",
    suffix="基于示例判断下面评论的情感。\n评论：{text}\n情感：",
    input_variables=["text"]
)



llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)


chain = few_shot_prompt | llm
print(chain.invoke({"text": "物流很快，包装也很用心，非常满意！"}))