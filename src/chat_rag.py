import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from guardrails import validate_query

#load the environment variables from the .env file
load_dotenv()

#fetch the Groq API key from environment variables
groq_api_key = os.getenv('GROQ_API_KEY')

#initialize the embedding model
embedding_model = HuggingFaceEmbeddings(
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

#initialize llm with the Groq API key
llm = ChatGroq(
    groq_api_key = groq_api_key,
    model = "llama-3.1-8b-instant",
    temperature = 0.3
)

print('Document Intelligence Assistant')
print('Type "exit" to quit.\n')

while True:
    #get user query input
    query = input('Enter your question:')
    if query.lower() == "exit":
        print('Goodbye!')
        break

    #validate the user query using guardrails
    is_valid, message = validate_query(query)
    if not is_valid:
        print(f'\nBlocked Query: {message}')
        print('\n'+'-'*60+'\n')
        continue

    #retrieve relevant chunks based on the user query
    retrieved_docs = retriever.invoke(query)

    #combine the retrieved chunks into a single context string
    context = '\n\n'.join(
        [doc.page_content for doc in retrieved_docs]
        )
    #prompt template for the LLM
    prompt = f"""
    you are a Document Intelligence Assistant
    System information:
    - LLM Model: Llama 3.1 8B Instant
    - Embedding Model: all-MiniLM-L6-v2
    - Vector Database: FAISS

    Answer the following question based on the context below:
    If the answer is not found in the context, say "I don't know!"
    If the user aks questions about the system information, answer based on the system information provided above.
                        
    Context:
    {context}
    Question:
    {query}
    """
    #get answer from the LLM
    response = llm.invoke(prompt)
    #print the final response
    print(f'\nAnswer:')
    print(response.content)
    print('\n'+'-'*60+'\n')