
from fastapi.testclient import TestClient

import api


client = TestClient(api.app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "running" in response.json()["message"]


def test_health(monkeypatch):
    monkeypatch.setattr(api, "get_collection_count", lambda: 7)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["indexed_chunks"] == 7


def test_list_documents(monkeypatch):
    monkeypatch.setattr(
        api,
        "get_indexed_documents",
        lambda: ["employee_policy.pdf", "company_it_policy.pdf"],
    )
    monkeypatch.setattr(api, "get_collection_count", lambda: 7)

    response = client.get("/documents")

    assert response.status_code == 200
    assert len(response.json()["documents"]) == 2
    assert response.json()["total_chunks"] == 7


def test_ask_question(monkeypatch):
    fake_chunks = [
        {
            "source": "employee_policy.pdf",
            "text": "Employees receive 24 days of annual leave.",
            "distance": 0.12,
        }
    ]

    monkeypatch.setattr(
        api,
        "ask_question",
        lambda question: ("Employees receive 24 days.", fake_chunks),
    )

    response = client.post(
        "/ask",
        json={"question": "How many annual leave days?"},
    )

    assert response.status_code == 200
    assert "24 days" in response.json()["answer"]
    assert response.json()["sources"][0]["filename"] == "employee_policy.pdf"


def test_empty_question():
    response = client.post(
        "/ask",
        json={"question": "   "},
    )

    assert response.status_code == 400


def test_reject_non_pdf_upload():
    response = client.post(
        "/upload",
        files={"file": ("notes.txt", b"some text", "text/plain")},
    )

    assert response.status_code == 400


def test_upload_pdf(monkeypatch, tmp_path):
    monkeypatch.setattr(api, "DOCUMENT_FOLDER", tmp_path)

    def fake_index_pdf(file_path, source=None):
        assert file_path.exists()
        assert source == "sample.pdf"
        return 3

    monkeypatch.setattr(api, "index_pdf", fake_index_pdf)

    response = client.post(
        "/upload",
        files={"file": ("sample.pdf", b"fake PDF content", "application/pdf")},
    )

    assert response.status_code == 200
    assert response.json()["chunks_indexed"] == 3
    assert (tmp_path / "sample.pdf").exists()


def test_delete_document(monkeypatch):
    deleted = []

    monkeypatch.setattr(
        api,
        "delete_pdf",
        lambda filename: deleted.append(filename),
    )

    response = client.delete("/documents/sample.pdf")

    assert response.status_code == 200
    assert deleted == ["sample.pdf"]
