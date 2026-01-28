import streamlit as st
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain_ollama import ChatOllama
from langchain_community.embeddings import HuggingFaceEmbeddings
import tempfile

st.set_page_config(page_title="Chat with PDF using AI")
st.title("📄 Chat with PDF using AI (Local LLaMA-3)")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        pdf_path = tmp.name

    # 1️⃣ Load PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # 2️⃣ Chunking
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    # 3️⃣ Local Embeddings (FREE & STABLE)
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.from_documents(chunks, embeddings)

    # 4️⃣ Local LLM (Ollama – LLaMA-3)
    llm = ChatOllama(
        model="llama3",
        temperature=0
    )

    question = st.text_input("Ask a question from the PDF")

    if question:
        docs = vectorstore.similarity_search(question, k=5)
        context = "\n\n".join(doc.page_content for doc in docs)

        prompt = f"""
You are a document assistant.

Answer the question strictly using the context below.
If the context does not contain enough information, reply exactly:
"Not found in the document."

Context:
{context}

Question:
{question}
"""


        response = llm.invoke(prompt)

        st.write("### 🤖 Answer:")
        st.write(response.content)
