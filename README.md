# IntelliDocs AI — RAG Chatbot

## 🌐 Live Demo

[Launch IntelliDocs AI](https://kunal-intellidocs.streamlit.app/)

**Task ID:** L2-01

## Overview

IntelliDocs AI is a Retrieval-Augmented Generation (RAG) chatbot that answers user questions using information retrieved from PDF and TXT documents.

The application combines semantic search with a large language model to generate context-aware responses and reduce hallucinations.

## Features

- PDF and TXT document ingestion
- Automatic text extraction
- Recursive text chunking
- Local embedding generation
- ChromaDB vector store integration
- Semantic similarity search
- Context-aware AI responses
- Retrieved source references
- Unknown information handling
- Environment-based configuration
- Modular Python architecture

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| LangChain | LLM orchestration |
| Groq API | Hosted LLM inference |
| GPT-OSS 20B | Response generation |
| FastEmbed | Local embedding generation |
| BAAI/bge-small-en-v1.5 | Embedding model |
| ChromaDB | Vector storage and retrieval |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment configuration |

## Architecture

```mermaid
flowchart TD
    A[PDF and TXT Documents] --> B[Document Loader]
    B --> C[Text Chunking]
    C --> D[FastEmbed Embeddings]
    D --> E[ChromaDB Vector Store]
    F[User Question] --> G[Similarity Search]
    E --> G
    G --> H[Retrieved Context]
    H --> I[LangChain Prompt Template]
    F --> I
    I --> J[Groq LLM]
    J --> K[Answer and Retrieved Sources]
```

## Project Structure

- `config.py` — Application configuration
- `document_loader.py` — Document extraction and chunking
- `vector_store.py` — Embeddings, vector storage and retrieval
- `rag_chatbot.py` — RAG pipeline and LLM integration
- `main.py` — Command-line interface
- `documents/` — Input documents
- `requirements.txt` — Python dependencies
- `.env.example` — Example environment configuration

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Copy `.env.example` to `.env`.
5. Add a valid Groq API key.
6. Place PDF or TXT documents inside the `documents` folder.
7. Run:

   `python main.py`

The embedding model is downloaded automatically on the first run.

## Retrieval Strategy

The application extracts text from documents and divides it into chunks of up to 800 characters with a 150-character overlap.

FastEmbed converts each chunk into a numerical vector. These vectors are stored in ChromaDB.

When a user submits a question, semantic similarity search retrieves the top three relevant chunks. The retrieved context and question are passed to the LLM through a LangChain prompt template.

The model is instructed to answer using the supplied document context and acknowledge when information is unavailable.

## Sample Test Results

The following results were obtained using the fictional company policy document.

| Question | Actual Answer |
|---|---|
| How many paid leaves do employees get? | 18 paid leaves per year |
| What is the probation period? | 3 months |
| Can employees work remotely? | Twice a week with manager approval |
| What is the notice period? | 60 days |
| Who is the CEO of the company? | I could not find this information in the provided documents. |

## Design Decisions

- Local embeddings reduce dependency on external embedding APIs.
- FastEmbed avoids requiring the heavier PyTorch framework.
- ChromaDB provides semantic vector retrieval.
- Chunk overlap helps preserve contextual information.
- Modular code improves readability and maintainability.
- Source metadata improves retrieval transparency.
- Context-restricted prompts help reduce hallucinations.

## Limitations

- Scanned PDFs require additional OCR support.
- The vector store is rebuilt when the application starts.
- Retrieved sources may include irrelevant documents.
- Responses are not guaranteed to be completely accurate.
- The application requires internet access for LLM generation.
- Questions are processed independently without conversational memory.

## Future Improvements

- Persistent vector storage
- Web-based document upload interface
- Conversational RAG
- Hybrid search
- Retrieval relevance filtering
- Verified answer citations