from langchain_community.document_loaders import PyMuPDFLoader

file_path = r'file/sample_document.pdf'


# file_path = r'D:\Tools\my-python-journey\my-python-journey\2_rag_basis\file\sample_document.pdf'

doc = PyMuPDFLoader(file_path).load()

print(doc)
print(type(doc))

# print(doc[0])

print(doc[0].page_content)


for idx,docs in enumerate(doc,1):
    print(f"第{idx}页：内容如下：")
    print(docs.page_content)
    print(f"第{idx}页：元信息如下：")
    print(docs.metadata)

    print('---' * 60)
    print('\n\n')