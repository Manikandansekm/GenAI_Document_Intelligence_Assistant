
from langchain_community.document_loaders import PyPDFLoader

# path to the PDF file
pdf_path = 'data/sample_pdfs/2405.11029v1.pdf'

#load the PDF document using PyPDFLoader
loader = PyPDFLoader(pdf_path)
documents = loader.load()

#print basic information about the loaded document
print(f'Number of pages laoded: {len(documents)}')

print('\nContent of the first page:\n')
print(documents[0].page_content)
