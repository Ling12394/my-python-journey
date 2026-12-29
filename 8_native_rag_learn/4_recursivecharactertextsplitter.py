from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

file_path = r'D:\Tools\my-python-journey\my-python-journey\file\历史文化.txt'

# 1.加载文档
loader = TextLoader(file_path=file_path, encoding="utf-8")
documents = loader.load()
print(len(documents))


# 2.创建 RecursiveCharacterTextSplitter 对象
splitter = RecursiveCharacterTextSplitter(
    chunk_size=60,
    chunk_overlap=8,
    separators=["\n\n", "\n", "。", "，", "、", " ", ""],
    length_function=len
)

chunks = splitter.split_text(documents[0].page_content)

for i,chunk in enumerate(chunks,1):
    print(f"--- 块 {i} (长度: {len(chunk)}) ---")
    print(chunk)
    print()