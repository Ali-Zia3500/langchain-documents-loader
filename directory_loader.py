from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path='C:\\Users\\HP\\OneDrive\\Desktop\\LangChain\\Documents_Loaders\\books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

#--------------------------------------------------------
#  Load vs Lazy_LOAD
docs = loader.load()

for documents in docs:
    print(documents.metadata)


# LAZY_LOAD
docs = loader.lazy_load()

for documents in docs:
    print(documents.metadata)

#------------------------------------------------

print(len(docs))

print(docs[0].metadata)
print(docs[0].page_content)

