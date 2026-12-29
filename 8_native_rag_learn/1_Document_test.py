from langchain_core.documents import Document

document = Document(
    page_content="这是一个文本的描述",
    metadata={"source":"数据源描述","page":"0"}
)

print(document.metadata)
print(document.page_content)