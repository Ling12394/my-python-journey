from langchain_community.document_loaders import TextLoader

file_path = r'D:\Tools\my-python-journey\my-python-journey\file\中秋节.txt'


loader = TextLoader(file_path=file_path,encoding='utf-8')
doc = loader.load()
print(doc[0].page_content)