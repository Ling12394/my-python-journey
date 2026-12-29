from langchain_ollama import OllamaEmbeddings

# 使用本地 Ollama 的 qwen3-embedding:0.6b 模型
embedding_model = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# 批量处理多个文本
texts = ["手机没电了，我需要充电", "我的手机电量耗尽，得去充电"]
results = embedding_model.embed_documents(texts)

for text, vector in zip(texts, results):
    print(f"文本：{text}")
    print(f"向量维度：{len(vector)}")
    print(f"向量：{vector}...\n")