# Naive - RAG: Modular Retrieval Augmented Generation

A production-ready RAG (Retrieval-Augmented Generation) system built with Python, LangChain (LCEL), and Groq. This project features a decoupled service architecture, allowing you to swap embedding providers, vector databases, or LLMs with simple configuration changes.

## 🏗 Project Architecture

The system follows a Service-Factory Pattern to ensure scalability and maintainability.

![alt text](mermaid-diagram.png)

📂 Directory Structure

    src/
    │
    ├── core/
    │   ├── config_loader.py
    │   ├── data_loader.py
    │   └── text_splitter.py
    │
    ├── services/
    │   ├── embeddings/
    │   ├── vectorstore/
    │   └── llm/
    │
    ├── pipeline.py
    │
    config/
    │   └── settings.yaml
    │
    data/
    ├── raw/
    └── vector_db/

Descriptions:

src/core/ → Core utilities for configuration, PDF ingestion (PyMuPDF), and text splitting

src/services/ → Pluggable providers for Embeddings, VectorStore (ChromaDB), and LLM (Groq)

src/pipeline.py → The "Brain" implementing the LangChain Expression Language (LCEL)

config/ → Centralized YAML settings

# 🚀 Key Features

* Modular Design: Switch between local and cloud providers via settings.yaml

* LCEL Implementation: Modern LangChain syntax for optimized data flow

* Real-time Streaming: Token-by-token output using .stream()

* Persistent Storage: Local vector persistence in data/vector_db/

* Path-Aware: Uses pathlib for OS-independent execution (Windows/Linux)

## 🛠 Setup & Installation
### 1. Clone the Repository
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
### 2. Install Dependencies
pip install langchain langchain-community langchain-groq langchain-huggingface chromadb pymupdf python-dotenv pyyaml
### 3. Environment Variables

        Create a .env file in the root directory:

        GROQ_API_KEY=your_groq_api_key_here
        HF_TOKEN=your_huggingface_token_here


### 4. Configuration

Modify config/settings.yaml:

data:
  raw_path: "data/raw"

processing:
  chunk_size: 1000
  chunk_overlap: 200

vectorstore:
  active_provider: "chroma"
  providers:
    chroma:
      persist_directory: "data/vector_db"
      collection_name: "hr_docs"

## 📖 Usage
### 1. Ingest Data

Place your PDFs inside:

data/raw/
### 2. Run the Application
python main.py
### 3. Chat

* Enter your questions in the terminal

* The system retrieves context from your PDFs

* Responses are streamed in real-time via Groq

## 🛠 Tech Stack

| Component       | Technology                |
| --------------- | ------------------------- |
| Orchestration   | LangChain (LCEL)          |
| LLM Inference   | Groq (LPU Acceleration)   |
| Vector Database | ChromaDB (Local)          |
| Embeddings      | HuggingFace Inference API |
| PDF Parsing     | PyMuPDF (fitz)            |



## 📌 Notes

* Easily extendable to other vector databases like Weaviate, Pinecone, Qdrant later.

* Supports swapping embedding providers (OpenAI, HuggingFace, etc.)

* Designed for production ready modularity