# 📘 GenAI Document Intelligence Assistant

## Overview

GenAI Document Intelligence Assistant is a Retrieval-Augmented Generation (RAG) application that allows users to upload documents and ask natural language questions about their content.

The system processes uploaded documents, breaks down into chunks & converts them into vector embeddings, stores them in a FAISS vector database, retrieves relevant context for user queries, and generates accurate answers using a Large Language Model (LLM).

---

## ✨ Features

- 📄 Upload PDF, DOCX, and TXT files
- ⚙️ Automatic document parsing and processing
- ✂️ Intelligent text chunking
- 🔎 Semantic search using embeddings
- 🧠 FAISS vector database for retrieval
- 🔗 Retrieval-Augmented Generation (RAG) pipeline
- 🚀 Groq LLM integration (Llama 3.1 8B Instant)
- 🛡️ Guardrails for query validation & safety
- 💬 Interactive Streamlit UI
- 📚 Context-aware question answering

---

## 🏗️ System Architecture

### Document Ingestion Flow

Upload Document
→ Document Loader
→ Text Chunking
→ HuggingFace Embeddings
→ FAISS Vector Store


### Query Flow

User Query
→ Streamlit UI
→ Guardrails Validation
→ Retriever
→ FAISS Vector Store
→ Context Retrieval
→ Groq LLM
→ Generated Response


---

## 🛠️ Technology Stack

### Frontend
- Streamlit

### LLM
- Groq API
- Llama 3.1 8B Instant

### Embeddings
- sentence-transformers/all-MiniLM-L6-v2

### Vector Database
- FAISS

### Frameworks & Libraries
- LangChain
- LangChain Community
- LangChain Groq
- LangChain HuggingFace
- Python

---

## 📂 Project Structure

GenAI_Document_Intelligence_Assistant/

├── app.py
├── src/
│ ├── loader.py
│ ├── chunking.py
│ ├── embeddings.py
│ ├── vectorstore.py
│ ├── retriever.py
│ ├── llm.py
│ ├── rag_pipeline.py
│ ├── chat_rag.py
│ ├── guardrails.py
│ └── prompt_template.py
│
├── data/
├── faiss_index/
├── screenshots/
├── requirements.txt
└── README.md


---

## ⚙️ Installation & Setup

1️⃣ Clone Repository
```bash
git clone <repository-url>
cd GenAI_Document_Intelligence_Assistant

2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows 

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables
Create a .env file:
GROQ_API_KEY=your_api_key_here

5️⃣ Run Application
streamlit run app.py



💡 Sample Questions
What skills are mentioned in the document?
Summarize the document.
What technologies are used?
What projects are described?
What is the candidate's experience?


🛡️ Guardrails

The system includes query validation to detect:

Prompt injection attempts
Unsafe or malicious queries
Sensitive or restricted requests

Invalid queries are blocked before reaching the LLM.

📌 Workflow Summary
User uploads document
Document is parsed and chunked
Embeddings are generated
Stored in FAISS vector DB
User asks a question
Guardrails validate query
Retriever fetches relevant chunks
Groq LLM generates response
Answer displayed in Streamlit UI


🚀 Future Enhancements
Multi-document chat support
Conversation memory
Source citations in responses
Cloud deployment (AWS / Azure / GCP)
Authentication system
Support for scanned PDFs (OCR)


👨‍💻 Conclusion

This project demonstrates a full Retrieval-Augmented Generation (RAG) pipeline using LangChain, FAISS, HuggingFace embeddings, and Groq LLM. It enables intelligent document interaction with safety guardrails and a simple Streamlit interface.