# Intelligent Document Q&A Assistant (RAG)

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask natural-language questions about their contents.

The application retrieves relevant document passages using semantic search and generates context-aware answers using a locally hosted LLM.

## Features

- Upload and index PDF documents.
- Extract and split document text into chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store and retrieve document chunks using ChromaDB.
- Generate answers using Ollama and Llama 3.2.
- Ask questions through a Streamlit chat interface.
- Manage uploaded documents.
- Access functionality through a FastAPI REST API.
- Run the backend inside Docker.
- Automated tests using pytest.
- Application logging and error handling.

## Architecture

```text
              PDF Documents
                    |
                    v
             PDF Text Extraction
                    |
                    v
                 Chunking
                    |
                    v
          Sentence Transformers
             (Embeddings)
                    |
                    v
                ChromaDB
             (Vector Store)
                    |
User Question ------+
       |
       v
  Query Embedding
       |
       v
  Semantic Retrieval
       |
       v
 Relevant Context
       |
       v
  Prompt Construction
       |
       v
   Ollama (Llama 3.2)
       |
       v
   Generated Answer
       |
       v
  Streamlit / FastAPI
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core development |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Ollama | Local LLM execution |
| Llama 3.2 (3B) | Answer generation |
| Streamlit | User interface |
| FastAPI | REST API |
| Docker | Containerization |
| Pytest | Automated testing |
| Git and GitHub | Version control |

## Project Structure

```text
RagProject/
├── data/
│   └── documents/
├── src/
│   ├── document_loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retrieval.py
│   └── generator.py
├── tests/
│   ├── test_rag.py
│   └── test_api.py
├── logs/
├── chroma_db/
├── main.py
├── app.py
├── api.py
├── rebuild_index.py
├── logger_config.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/rag-document-qa-assistant.git
cd rag-document-qa-assistant
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Download Ollama from https://ollama.com/

Pull the required model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running.

### 5. Start the Streamlit application

```bash
streamlit run app.py
```

### 6. Start the FastAPI server

In another terminal:

```bash
uvicorn api:app --reload
```

API documentation:

http://localhost:8000/docs

## Docker Setup

Make sure Docker Desktop and Ollama are running.

Build the Docker image:

```bash
docker compose build
```

Start the application:

```bash
docker compose up -d
```

Access the API:

- API: http://localhost:8000/
- Swagger documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

The Docker configuration connects to Ollama running on the Windows host.

Stop the container:

```bash
docker compose down
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/upload` | Upload and index a PDF |
| GET | `/documents` | List indexed documents |
| POST | `/ask` | Ask a question |
| DELETE | `/documents/{filename}` | Delete a document |

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

Tests cover document question answering and API functionality.

## Example Questions

- How many days of annual leave do employees receive?
- How many days of sick leave are available?
- How long is maternity leave?
- How often must employees change their passwords?

The application uses retrieved document content to ground its answers.

## Future Improvements

- Improve chunking and retrieval strategies.
- Add document-level access control.
- Support additional file formats.
- Add retrieval evaluation metrics.
- Improve response speed and model performance.
- Add cloud deployment and monitoring.

## Author

Developed as a Python-based Retrieval-Augmented Generation project demonstrating document processing, semantic search, local LLM integration, API development, automated testing, and containerization.
