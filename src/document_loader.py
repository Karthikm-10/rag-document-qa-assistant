
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from logger_config import logger


def load_pdf(file_path):
    """Extract text from a PDF file safely."""

    file_path = Path(file_path)

    if not file_path.exists():
        logger.error("PDF file not found: %s", file_path)
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    try:
        reader = PdfReader(str(file_path))

        if reader.is_encrypted:
            logger.warning("Encrypted PDF: %s", file_path.name)
            raise ValueError(
                "This PDF is password-protected."
            )

        text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        if not text.strip():
            logger.warning(
                "No extractable text found in %s",
                file_path.name
            )
            raise ValueError(
                "No extractable text found. "
                "The PDF may contain scanned images."
            )

        logger.info(
            "Successfully extracted text from %s",
            file_path.name
        )

        return text

    except PdfReadError as error:
        logger.exception(
            "Could not read PDF: %s",
            file_path.name
        )
        raise ValueError(
            f"The PDF is corrupted or unreadable: {file_path.name}"
        ) from error
