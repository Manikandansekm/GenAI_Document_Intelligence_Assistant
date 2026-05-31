import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

#load environment variables from .env file
load_dotenv()

#fetch the Groq API key from environment variables
groq_api_key = os.getenv('GROQ_API_KEY')

#initlialize embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name = 'sentence-transformers/all-MiniLM-L6-v2'
)

#load vector store from disk
vector_store = FAISS.load_local(
    'faiss_index',
    embedding_model,
    allow_dangerous_deserialization = True
)

#create a retriever from the loaded vector store
retriever = vector_store.as_retriever(
    search_type = 'similarity',
    search_kwargs = {'k' : 3}
)

#initialize the chatgroq model with the API key
llm = ChatGroq(
    api_key = groq_api_key,
    model = "llama-3.1-8b-instant",
    temperature = 0.3
)

#user query
query = "What are transformers?"

#retrieve relevant chunks based on the user query
retrieved_docs = retriever.invoke(query)

#combine the retrieved chunks into a single context string
context = "\n\n".join(
    [doc.page_content for doc in retrieved_docs]
)

#prompt template for the LLM
prompt = f"""
you are an AI assistant that provides concise and accurate answers based on the provided context.
Answer the following question based on the context below:
if the answer is not found in the context, say "I don't know".

Context:
{context}

Question:
{query}
"""
#generate a response from the LLM using the prompt
response = llm.invoke(prompt)

#print final response
print("\n Generated Response:\n")
print(response.content)