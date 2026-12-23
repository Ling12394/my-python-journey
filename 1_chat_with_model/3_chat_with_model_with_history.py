import os
from openai import OpenAI

# 1.创建模型客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)

user_input01 = '你好，我是小罗'
completion = client.chat.completions.create(
    model='deepseek-v4.1-flash-1017',
    messages=[{'role': 'user', 'content': user_input01}]
)

assistant_reply01 = completion.choices[0].message.content
print(assistant_reply01)

print('*' * 40)

user_input02 = '我是谁'

completion = client.chat.completions.create(
    model='deepseek-v4.1-flash-1017',
    messages=[{'role': 'user', 'content': user_input01},
              {'role':'assistant','content':assistant_reply01},
              {'role': 'user', 'content': user_input02}]
)

assistant_reply02 = completion.choices[0].message.content
print(assistant_reply02)
