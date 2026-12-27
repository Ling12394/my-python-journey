from langchain_community.chat_message_histories import FileChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage



chat_session_id = "123"

memory_saver = FileChatMessageHistory(
    file_path=f"{chat_session_id}_session_store.txt",
    encoding="utf-8",
)

print(memory_saver.messages)