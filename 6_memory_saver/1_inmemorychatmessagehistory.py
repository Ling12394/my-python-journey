from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage

memory_saver = InMemoryChatMessageHistory()

memory_saver.add_user_message(HumanMessage(content="你是谁？"))
memory_saver.add_ai_message(AIMessage(content="我是qwen"))

print(memory_saver.messages)