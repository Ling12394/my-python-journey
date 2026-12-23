import os
from openai import OpenAI

# 1.创建模型客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)

completion = client.chat.completions.create(
    model='deepseek-v4.1-flash-1017',
    messages=[{'role': 'user', 'content': '你好，我是小罗'}]
)

print(completion.choices[0].message.content)

print('*' *40)

completion = client.chat.completions.create(
    model='deepseek-v4.1-flash-1017',
    messages=[{'role': 'user', 'content': '我的名字是什么？'}]
)

print(completion.choices[0].message.content)