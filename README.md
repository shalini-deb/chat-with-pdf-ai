# Chat with PDF using AI (Local LLaMA-3)

## Overview

This project is a LLM-powered Chat with PDF application built as part of the AI Prototyping Engineer Practical Assessment. It allows users to upload a PDF document and ask questions about its content. The system uses a Retrieval-Augmented Generation (RAG) approach to ensure answers are grounded strictly in the document and to prevent hallucinations. The application is implemented with a local Large Language Model (LLaMA-3), making it fully functional without relying on paid external APIs.

## Project Approach

The project follows a Retrieval-Augmented Generation (RAG) pipeline:

### 1. Document Ingestion
- **User uploads a PDF file via a Streamlit UI.**
- **The PDF is loaded and parsed into text using PyPDFLoader.**

### 2. Chunking Strategy
- **The document text is split into smaller overlapping chunks using RecursiveCharacterTextSplitter.**
- **This improves semantic search accuracy and ensures relevant context retrieval.**

### 3. Embedding Generation
- **Each chunk is converted into vector embeddings using a local sentence-transformer model (all-MiniLM-L6-v2).**
- **This avoids API costs and improves reproducibility.**

### 4. Vector Storage
- **Embeddings are stored in a FAISS vector database for fast similarity search.**
  
### 5. Retrieval
- **When a user asks a question, the system retrieves the most relevant chunks from FAISS using similarity search.**

### 6. LLM Response Generation
- **Retrieved context is passed to a local LLaMA-3 model via Ollama.**
- **The model is prompt-constrained to answer only from the provided context.**
- **If the answer is not present, the system explicitly responds with:**
                 "Not found in the document."
#### This design ensures accuracy, transparency, and hallucination control.

## Design Decisions & Trade-offs

### Why RAG?
- **Prevents hallucinations by grounding responses in document content.**
- **Scales better than passing entire documents to the LLM.**

### Why Local LLaMA-3 (Ollama)?
- **Avoids API quota and billing issues.**
- **Fully offline and reproducible.**
- **Demonstrates real-world engineering trade-offs.**
- **Suitable for rapid prototyping and assessments.**

### Why FAISS?
- **Lightweight, fast, and easy to integrate.**
- **Ideal for local vector similarity search.**

### Why Local Embeddings?
- **No dependency on paid APIs.**
- **Stable and consistent embeddings.**
- **Faster iteration during development.**

## Tech Stack

- **Languages & Frameworks :** Python , Streamlit – Web UI
- **AI / ML Components :** LLaMA-3 (via Ollama) – Large Language Model, Sentence Transformers – Text embeddings, FAISS –Vector database, LangChain – Orchestration framework
- **Libraries Used :** Streamli, langchain, langchain-community, langchain-ollama, sentence-transformers, faiss-cpu,pypdf

## Setup & Installation

### 1. Clone the Repository : 
- **`git clone https://github.com/<your-username>/chat-with-pdf-ai.git`**
- **cd chat-with-pdf-ai**

### 2. Create & Activate Virtual Environment
- **`python3 -m venv venv`**
- **`source venv/bin/activate`**

### 3. Install Dependencies

- **`pip install -r requirements.txt `**

### 4. Install Ollama
- **Download and install Ollama from:**
- **`ollama --version `**

### 5. Download LLaMA-3 Model
-**`ollama run llama3`**

### 6. Run the Application
- **`streamlit run app.py`**
- **Open the provided **`localhost URL`** in your browser.**
- **Upload a PDF.**
- **Ask questions related to the document.**
- 
#### Example of questions :
- What is the title of the document?
- What is Task 1 about?
- What are the submission requirements?

## Hallucination Control
The system is explicitly designed to:
- **Answer only from retrieved document context.**
- **Return **`"Not found in the document"`** when information is missing.**
#### This ensures trustworthy and explainable responses.










