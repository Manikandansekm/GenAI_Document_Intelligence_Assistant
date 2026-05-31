from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# path to the PDF file
pdf_path = 'data/sample_pdfs/2405.11029v1.pdf'

#load the PDF document using PyPDFLoader
loader = PyPDFLoader(pdf_path)
documents =loader.load()

#initialize text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 50
)

#split the loades document into smaller chunks
chunks = text_splitter.split_documents(documents)

#print basic information about the chunks
print(f'Number of chunks created: {len(chunks)}')

#print the content of the first chunk
print('\n Content of the first chunk:\n')
print(chunks[0].page_content)

#print the content of the second chunk
print('\n Content of the second chunk:\n')
print(chunks[1].page_content)