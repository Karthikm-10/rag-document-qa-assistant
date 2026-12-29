# RAG Document Q&A Assistant

An intelligent document question-answering application built using Retrieval-Augmented Generation (RAG). Upload PDF documents and ask questions in natural language to receive context-aware answers based on the uploaded content.

## 🚀 Live Demo

**[Try the Live Application](https://rag-document-app-assistant-m63v9tq7xvzjkfjtdtd6hn.streamlit.app/)**

## Features

- PDF document upload and text extraction
- Intelligent text chunking
- Semantic embeddings using Sentence Transformers
- Vector database storage and retrieval using ChromaDB
- Context-aware answer generation using Groq LLM
- Interactive chat interface built with Streamlit
- REST API built with FastAPI
- Docker containerization
- Automated testing using Pytest

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| LLM | Groq |
| Frontend | Streamlit |
| Backend API | FastAPI |
| Containerization | Docker |
| Testing | Pytest |


## Architecture

### Document Indexing and Question Answering Pipeline

```mermaid
flowchart TD
    A[PDF Document Upload] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Sentence Transformers]
    D --> E[(ChromaDB Vector Database)]

    F[User Question] --> G[Query Embedding]
    G --> H[Semantic Retrieval]
    E --> H
    H --> I[Relevant Document Context]
    I --> J[Groq LLM]
    J --> K[Generated Answer]
    K --> L[Streamlit Chat Interface]
```

### Workflow

1. Upload PDF documents.
2. Extract text and divide it into chunks.
3. Generate embeddings and store them in ChromaDB.
4. Convert user questions into embeddings.
5. Retrieve relevant document chunks.
6. Pass retrieved context to Groq.
7. Display the generated answer in Streamlit.


## Run Locally

Clone the repository:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/rag-document-qa-assistant.git
cd rag-document-qa-assistant
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your `.env` file:

```env
RAG_LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
```

Start the application:

```bash
streamlit run app.py
```

## Run Tests

```bash
pytest -v
```

## Project Status

- Live application deployed on Streamlit Community Cloud.
- Automated tests: 13 passed.
- GitHub repository maintained with version control.

## Security

Never commit API keys, `.env` files, or private documents to GitHub.
