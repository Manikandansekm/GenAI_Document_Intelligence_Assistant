import streamlit as st
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
import os

import tempfile
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

from src.guardrails import validate_query

#load environment variables from .env file
load_dotenv()

#fetch the Groq API key from environment variables
groq_api_key = os.getenv('GROQ_API_KEY')

#initialize embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name = 'sentence-transformers/all-MiniLM-L6-v2'
)

#llm initialization
llm = ChatGroq(
    api_key = groq_api_key,
    model = "llama-3.1-8b-instant",
    temperature = 0.3
)

#page congiguration
st.set_page_config(
    page_title = 'GenAI Document Intelligence Assistant',
    page_icon = '📄',
    layout = 'wide'
)

#title and description
st.title('GenAI Document Intelligence Assistant')

st.markdown(
    """
    Ask questions about your documents and get instant answers with our GenAI Document Intelligence Assistant! Simply upload your files.
    """
)

#sidebar for file upload
with st.sidebar:
    st.header("Upload your documents")
    uploaded_files = st.file_uploader(
        "Choose files", 
        type = ['pdf','docx','txt'], 
        accept_multiple_files = True
    )
    if uploaded_files:
        uploaded_file = uploaded_files[0]
        file_extension = uploaded_file.name.split('.')[-1].lower()
        with tempfile.NamedTemporaryFile(
            delete = False,
            suffix = f".{file_extension}"
        ) as temp_file:
            temp_file.write(uploaded_file.read())
            temp_file_path = temp_file.name
        st.success(f"{len(uploaded_files)} file(s) uploaded successfully!")

        #load the uploaded document based on file type
        if file_extension == "pdf":
            loader = PyPDFLoader(temp_file_path)
        elif file_extension == "docx":
            loader = Docx2txtLoader(temp_file_path)
        elif file_extension == "txt":
            loader = TextLoader(temp_file_path)
        else:
            st.error("Unsupported file type!")
            st.stop()
        documents = loader.load()

        #text splitting
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size = 500,
            chunk_overlap = 50
        )
        chunks = text_splitter.split_documents(documents)

        #create vector store and save to disk
        vector_store = FAISS.from_documents(
            chunks,
            embedding_model
        )
        retriever = vector_store.as_retriever(
            search_type = "similarity",
            search_kwargs = {"k": 3}
        )



#main area for question input and answer display
st.subheader(
    "Ask a question about your documents"
    )
query = st.text_input(
    "Enter your question here"
    )
if st.button('Get answer'):
    if not uploaded_files:
        st.warning("Please upload at least one document to get answers.")
    elif not query:
        st.warning("Please entere a question to get ansewers.")
    else:
        #validate the user query using guardrails
        is_valid, message = validate_query(query)
        if not is_valid:
            st.error(f'Blocked Query: {message}')
        else:
            #retrieve relevant chunks based on the user query
            st.write("Query passed guardrails")
            retrieved_docs = retriever.invoke(query)
            st.write("documennts retrieved from vector store")

        #combine the retrieved chunks into a single context string
        context = '\n\n'.join(
            [doc.page_content for doc in retrieved_docs]
        )
        st.write("context created from retrieved documents")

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
        st.write("response generated from LLM")
        #print the final response
        st.subheader("Answer:")
        st.write(response.content)