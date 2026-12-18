from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch

client = MongoClient('', tlsAllowInvalidCertificates= True)

api_key = ''
embeddings = OpenAIEmbeddings(api_key=api_key)

db = client['LDRPRag']
collection = db['textDoc']
vector_store = MongoDBAtlasVectorSearch(
    collection=collection,
    embedding = embeddings,
    index_name="LDRP_index"
)
query = "Jack is in which jungle?"

ans = vector_store.similarity_search(query=query,k=3)
print(ans)
context = " ".join(doc.page_content for doc in ans)

prompt =f"""answer based on following context Only.
if answer is not found in the context say you dont know,
Context:{context}
Question: {query}
"""

llm = ChatOpenAI(model='gpt-4.1-mini',api_key=api_key)
response = llm.invoke(prompt)
print("Answer",response.content)