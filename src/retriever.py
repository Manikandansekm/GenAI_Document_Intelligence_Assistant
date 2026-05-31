from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

#initialize HuggingFace embeddings
embedding_model =HuggingFaceEmbeddings(
    model_name = 'sentence-transformers/all-MiniLM-L6-v2'
)
#load the vector store from disk
vector_store = FAISS.load_local(
    'faiss_index',
    embedding_model,
    allow_dangerous_deserialization = True
)
#create a retriever from the loaded vector store
retriever = vector_store.as_retriever(
    search_type = 'similarity',
    search_kwargs = {'k':3}
)
#user query
query = 'What is Artificial Intelligence?'

#retrieve relevant chunks based on the user query
retrieved_docs = retriever.invoke(query)

#print the retrieved chunks
print(f'Top {len(retrieved_docs)} retrieved chunks for the query:\n')
for i, doc in enumerate(retrieved_docs, start = 1):
    print(f'\n--------chunk {i}--------\n:')
    print(doc.page_content)