from langchain_community.document_loaders import PyMuPDFLoader

file_path = r'D:\Tools\my-python-journey\my-python-journey\file\sample_document.pdf'


loader = PyMuPDFLoader(file_path=file_path)

#
# print(document[0].page_content)


# 3.lazy_load(): 惰性加载/懒加载
for doc in loader.lazy_load():
    print(doc.page_content)