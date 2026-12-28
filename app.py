
import os
from pathlib import Path

import streamlit as st

from main import (
    ask_question,
    index_pdf,
    delete_pdf,
)
from src.vector_store import (
    get_collection_count,
    get_indexed_documents,
)


st.set_page_config(
    page_title="RAG Document Assistant",
    page_icon="📚",
    layout="wide",
)

st.title("📚 RAG Document Assistant")

st.write(
    "Upload your documents and ask questions "
    "using AI-powered document search."
)

BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_FOLDER = BASE_DIR / "data" / "documents"
DOCUMENT_FOLDER.mkdir(parents=True, exist_ok=True)


if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar: document management
with st.sidebar:
    st.header("Document Management")

    uploaded_files = st.file_uploader(
        "Upload PDF documents",
        type=["pdf"],
        accept_multiple_files=True,
    )

    if st.button(
        "Index Documents",
        use_container_width=True,
    ):
        if not uploaded_files:
            st.warning("Please upload at least one PDF.")
        else:
            successful = 0

            with st.spinner("Indexing documents..."):
                for uploaded_file in uploaded_files:
                    filename = Path(uploaded_file.name).name
                    final_path = DOCUMENT_FOLDER / filename
                    temp_path = DOCUMENT_FOLDER / (
                        f".uploading_{filename}"
                    )

                    try:
                        temp_path.write_bytes(
                            uploaded_file.getvalue()
                        )

                        chunk_count = index_pdf(
                            temp_path,
                            source=filename,
                        )

                        os.replace(temp_path, final_path)

                        st.success(
                            f"{filename}: indexed "
                            f"({chunk_count} chunks)"
                        )

                        successful += 1

                    except Exception as error:
                        if temp_path.exists():
                            temp_path.unlink()

                        st.error(
                            f"Failed to index {filename}: {error}"
                        )

            if successful:
                st.session_state.messages = []
                st.rerun()

    st.divider()

    st.subheader("Indexed Documents")

    indexed_documents = get_indexed_documents()

    if indexed_documents:
        for document in indexed_documents:
            st.write(f"📄 {document}")
    else:
        st.info("No documents indexed yet.")

    st.caption(
        f"Total indexed chunks: {get_collection_count()}"
    )

    st.divider()

    st.subheader("Remove a Document")

    if indexed_documents:
        selected_document = st.selectbox(
            "Choose a document",
            indexed_documents,
        )

        if st.button(
            "Delete Document",
            type="secondary",
            use_container_width=True,
        ):
            try:
                delete_pdf(selected_document)

                st.session_state.messages = []

                st.success(
                    f"{selected_document} deleted successfully."
                )

                st.rerun()

            except Exception as error:
                st.error(f"Deletion failed: {error}")
    else:
        st.info("No documents available to delete.")


# Main chat interface
st.header("Ask your documents")

if get_collection_count() == 0:
    st.info(
        "Upload PDFs and click 'Index Documents' "
        "in the sidebar to begin."
    )

else:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                with st.expander("View sources"):
                    for source in message["sources"]:
                        st.write(f"- {source}")

    question = st.chat_input(
        "Ask a question about your documents..."
    )

    if question:
        st.session_state.messages.append({
            "role": "user",
            "content": question,
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner(
                "Searching documents and generating answer..."
            ):
                try:
                    answer, retrieved_chunks = ask_question(question)

                    sources = list(dict.fromkeys(
                        chunk["source"]
                        for chunk in retrieved_chunks
                    ))

                    st.markdown(answer)

                    if retrieved_chunks:
                        with st.expander("View source details"):
                            for chunk in retrieved_chunks:
                                st.markdown(
                                    f"**Document:** {chunk['source']}"
                                )
                                st.write(chunk["text"])
                                st.caption(
                                    "Retrieval distance: "
                                    f"{chunk['distance']:.4f}"
                                )
                                st.divider()

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                    })

                except Exception as error:
                    st.error(f"Something went wrong: {error}")
