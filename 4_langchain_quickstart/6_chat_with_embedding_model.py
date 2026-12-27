from langchain_ollama import OllamaEmbeddings

# 1.创建嵌入模型对象
embedding = OllamaEmbeddings(model="qwen3-embedding:0.6b")

# 2.向量化
vector = embedding.embed_query("你是谁？")

# 3.处理输出
print(vector)
print(len(vector))
