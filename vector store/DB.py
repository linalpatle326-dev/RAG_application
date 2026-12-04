from langchain_community.vectorstores import Chroma

from  langchain_huggingface import HuggingFaceEmbeddings

from dotenv import load_dotenv
load_dotenv()

from langchain_core.documents import Document

docs=[
    Document(page_content="python is used for programming", metadata={"source": "test1.txt"}),
    Document(page_content="deep learning is used in neural networks", metadata={"source": "test2.txt"}),
    Document(page_content="c is also used for programming", metadata={"source": "test3.txt"})
]


embedding_model=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore=Chroma.from_documents(documents=docs, 
                                  embedding=embedding_model, 
                                  persist_directory="C:\\Users\\linal\\OneDrive\\Desktop\\RAG\\vector store")

result=vectorstore.similarity_search("what is used for programming", k=2)

for r in result:
    print(r.page_content)
    retriever=vectorstore.as_retriever()

    docs=retriever.invoke("what is used for programming")
    for doc in docs:
        print(doc.page_content)