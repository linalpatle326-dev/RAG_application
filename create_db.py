#load pdf
#splitting the pdf into chunks
#create the embedding
#store in chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter, TokenTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
load_dotenv()

def create_database():
 data=PyPDFLoader("C:\\Users\\linal\\OneDrive\\Desktop\\RAG\\document loaders\\espm.pdf")

 docs=data.load()
 splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

 chunks=splitter.split_documents(docs)
 embedding_model=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

 vectorstore=Chroma.from_documents(documents=chunks,
                                  embedding=embedding_model,
                                  persist_directory="chroma-db"
                                  
 )
 return vectorstore                                 
