from langchain_community.document_loaders import WebBaseLoader

url="https://www.w3schools.com/sql/sql_quickref.asp"
data=WebBaseLoader(url)
docs=data.load()
print(docs[0].page_content)