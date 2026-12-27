from langchain_core.prompts import PromptTemplate
import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)

# 2. 调用模型
# 2.1. 准备提示词模板
prompt_template = PromptTemplate.from_template(
"""
请为下面这款产品写一段介绍文案：

产品：一款主打降噪和长续航的无线蓝牙耳机
目标人群：通勤上班族、学生
要求：
1. 开头一句话点明核心卖点
2. 中间分两点说明降噪和续航
3. 结尾用一句行动号召
4. 语言简洁，适合电商详情页
"""
)
# prompt = prompt_template.format_prompt()

chain = prompt_template | llm

result = chain.invoke({})


print(result.content)