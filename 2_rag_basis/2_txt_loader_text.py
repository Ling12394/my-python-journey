from langchain_community.document_loaders import TextLoader

file_path = r'file/UFC.txt'

doc = TextLoader(file_path,encoding='utf-8').load()

print(doc)

print(doc[0].page_content)