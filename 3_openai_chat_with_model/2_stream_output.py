import os
from openai import OpenAI

# 1.创建模型客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)

completion = client.chat.completions.create(
    model='deepseek-v4.1-flash-1017',
    messages=[{'role': 'system', 'content': '你是小陈'},
              {'role': 'user', 'content': '你是谁'}
              ],
    stream=True
)

for chunk in completion:
    print(chunk.model_dump_json())
    # if chunk.choices:
    #     content = chunk.choices[0].delta.content
    #     if content:
    #         print(content, end='', flush=True)
    # if hasattr(chunk, 'usage') and chunk.usage:
    #     print(f"\n\nToken消耗情况：{chunk.usage}")

