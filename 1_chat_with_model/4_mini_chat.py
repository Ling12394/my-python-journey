import os
from openai import OpenAI, OpenAIError
import sys

# 1.创建模型客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)

# 初始化对话历史
messages = []

print("=" * 50)
print("AI 助手已启动！输入 'exit' 或 'quit' 退出对话")
print("=" * 50)

while True:

    user_input = input("\n你：")

    if user_input.lower() in ['exit', 'quit', '退出']:
        print("再见！")
        break

    messages.append({'role': 'user', 'content': user_input})

    # 调用模型
    try:
        completion = client.chat.completions.create(
            model="deepseek-v4.1-flash-1017",
            messages=messages
        )

        # 获取AI回复
        assistant_reply = completion.choices[0].message.content
        messages.append({'role': 'assistant', 'content': assistant_reply})

        print(f"AI：{assistant_reply}")

    except Exception as e:
        print(f"出错了：{e}")
        sys.exit(1)
