import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

#path to the PDF file
pdf_path = 'data/sample_pdfs/2405.11029v1.pdf'

#load the pdf document using PyPDFLoader
loader = PyPDFLoader(pdf_path)

#load the document and split it into smaller chunks
documents = loader.load()
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size =500,
    chunk_overlap =50
)
#split the loaded document into smaller chunks
chunks = text_splitter.split_documents(documents)

#initialize HuggingFace embeddings
embedding_model = HuggingFaceEmbeddings(
    model_name ='sentence-transformers/all-MiniLM-L6-v2'
)
#create a vector store using FAISS and add the chunks with their corresponding embeddings
vector_store = FAISS.from_documents(
    documents = chunks,
    embedding = embedding_model
)
#save the vector store to disk
vector_store.save_local('faiss_index')

print('vector store created and saved successfully!')
print(f'Total chunks stored: {len(chunks)}')