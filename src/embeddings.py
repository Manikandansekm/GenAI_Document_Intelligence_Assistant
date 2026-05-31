import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings

#path to the PDF file
pdf_path = 'data/sample_pdfs/2405.11029v1.pdf'

#load the PDF document using PyPDFLoader
loader = PyPDFLoader(pdf_path)
documents = loader.load()

#intialize text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 50
)

#split the loaded document into smaller chunks
chunks = text_splitter.split_documents(documents)

#initialize HuggingFace embeddings
embedding_model = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    )
#generate embeddings for the chunks
embedding_vectors = embedding_model.embed_query(
    chunks[0].page_content
)

#print results
print(f'Total chunks created: {len(chunks)}')
print(f'Embedding vector length: {len(embedding_vectors)}')
print('\n First 10 values of embedding vector:\n')
print(embedding_vectors[:10])