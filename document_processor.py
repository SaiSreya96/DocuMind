
from pypdf import PdfReader


def extract_text_from_pdf(pdf_file):
    """Extract text from an uploaded PDF."""

    reader = PdfReader(pdf_file)

    extracted_text = ""

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text()

        if page_text:
            extracted_text += f"\n{page_text}\n"

    return extracted_text


def split_text_into_chunks(text, chunk_size=500, overlap=100):
    """Split document text into smaller overlapping chunks."""

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
