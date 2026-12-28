"""
大模型的配置文件：1）模型名称与接口地址。2）模型参数配置
"""
import os

# 0.模型服务接口地址
BASE_URL = "https://llm-qqen8vc684r83lpm.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"

# 1.模型名称：要使用的模型名称
INTENT_RECOGNIZE_MODEL = "deepseek-v4.1-flash-1017"
LLM_MODEL = "deepseek-v4.1-flash-1017"

# 2.temperature：温度参数，用于控制模型的输出随机性。
"""
如果temperature越大，模型的输出越随机；
如果temperature越小，模型的输出越确定。
"""
LLM_TEMPERATURE = 0.3

# 3.最大输出长度：用于限制模型的输出长度，防止模型输出过长。
LLM_MAX_OUTPUT_LENGTH = 1024