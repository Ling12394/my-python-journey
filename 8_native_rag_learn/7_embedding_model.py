from langchain_ollama import OllamaEmbeddings

# 使用本地 Ollama 的 qwen3-embedding:0.6b 模型
embedding_model = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

user_input = "手机没电了，我需要充电"
result = embedding_model.embed_query(user_input)
print(type(result))
print(len(result))
print(result)