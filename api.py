
import os
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from main import ask_question, index_pdf, delete_pdf
from src.vector_store import (
    get_collection_count,
    get_indexed_documents,
)

from logger_config import logger


app = FastAPI(
    title="RAG Document Q&A API",
    description="Ask questions about uploaded PDF documents.",
    version="1.0.0",
)

BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_FOLDER = BASE_DIR / "data" / "documents"
DOCUMENT_FOLDER.mkdir(parents=True, exist_ok=True)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "RAG Document Q&A API is running."
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "indexed_chunks": get_collection_count(),
    }


@app.post("/upload")
def upload_document(file: UploadFile = File(...)):
    filename = Path(file.filename or "").name

    if not filename or Path(filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported.",
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            prefix=".uploading_",
            dir=DOCUMENT_FOLDER,
            delete=False,
        ) as temp_file:
            temp_file.write(file.file.read())
            temp_path = Path(temp_file.name)

        chunk_count = index_pdf(
            temp_path,
            source=filename,
        )

        final_path = DOCUMENT_FOLDER / filename
        os.replace(temp_path, final_path)

        logger.info("API uploaded document: %s", filename)

        return {
            "message": "Document indexed successfully.",
            "filename": filename,
            "chunks_indexed": chunk_count,
        }

    except Exception as error:
        logger.exception("API document upload failed.")

        raise HTTPException(
            status_code=400,
            detail=f"Could not index PDF: {error}",
        )

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()

        file.file.close()


@app.get("/documents")
def list_documents():
    return {
        "documents": get_indexed_documents(),
        "total_chunks": get_collection_count(),
    }


@app.post("/ask")
def ask_documents(request: QuestionRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty.",
        )

    try:
        answer, retrieved_chunks = ask_question(question)

        return {
            "question": question,
            "answer": answer,
            "sources": [
                {
                    "filename": chunk["source"],
                    "text": chunk["text"],
                    "distance": chunk["distance"],
                }
                for chunk in retrieved_chunks
            ],
        }

    except Exception:
        logger.exception("API question-answering failed.")

        raise HTTPException(
            status_code=500,
            detail="Could not generate an answer.",
        )


@app.delete("/documents/{filename}")
def remove_document(filename: str):
    if Path(filename).name != filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename.",
        )

    try:
        delete_pdf(filename)

        logger.info("API deleted document: %s", filename)

        return {
            "message": "Document deleted successfully.",
            "filename": filename,
        }

    except Exception:
        logger.exception("API document deletion failed.")

        raise HTTPException(
            status_code=500,
            detail="Could not delete document.",
        )
