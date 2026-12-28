import os
import sys

# Add the parent directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI

from intent_recognize.intent_recognizer_with_structured_output import IntentRecognizer


llm = ChatOpenAI(
    model="deepseek-v4.1-flash-1017",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)

recognizer = IntentRecognizer(llm)

result = recognizer.recognize("我的订单号是06715421bjfab412")
print(type(result))
result = recognizer.recognize("我的订单号是06715421bjfab412", "human:我想退货。\nai:请你提供你的订单号。")
print(result)
result = recognizer.recognize("把我的地址改为北京海淀")
print(result)
result = recognizer.recognize("我的订单号是06715421bjfab412，我想查询我的订单，如果没发货就把地址改为北京海淀")
print(result)
result = recognizer.recognize("我想你了，AI宝贝")
print(result)
