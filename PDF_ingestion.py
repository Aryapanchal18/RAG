from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from pymongo import MongoClient
loader = PyPDFLoader(r"C:\Users\ADMIN\Desktop\Arya\RAG\machine_learning_guide.pdf")

api_key = ''
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 100
)

docs = text_splitter.split_documents(documents)
embeddings = OpenAIEmbeddings(api_key=api_key)
client = MongoClient('')

db = client['PDFRag']
collection = db['textDoc']

for doc in docs:
    embedding = embeddings.embed_query(doc.page_content)
    document_data = {
        "text" : doc.page_content,
        "embedding" : embedding
    }
    collection.insert_one(document_data)

print("Documents ingestion and Stored in MongoDB. ")    