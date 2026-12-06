# 📚 DocuMind

**AI-Powered Document Question Answering System**

DocuMind is a Python web app that lets you upload a PDF, extracts its text, and splits it into overlapping chunks, preparing the document for question answering.

## Features

- Upload PDF documents through a clean Streamlit interface
- Extract text from every page using `pypdf`
- Split text into overlapping chunks (default: 500 characters, 100 overlap) so context isn't lost between chunks
- View document statistics (total characters, total chunks)
- View the extracted text and individual chunks in expandable sections
- Friendly error message for scanned PDFs with no readable text

## Tech Stack

- **Python 3.11**
- **Streamlit** – web interface
- **pypdf** – PDF text extraction

## Project Structure

```
DocuMind/
├── app.py                 # Streamlit user interface
├── document_processor.py  # PDF text extraction and chunking logic
├── test_processor.py      # Simple test for the chunking function
├── requirements.txt       # Project dependencies
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/DocuMind.git
cd DocuMind
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

## Usage

1. Upload a text-based PDF (for example, lecture notes).
2. Click **Process Document**.
3. Review the character count, chunk count, extracted text, and generated chunks.

## Running the Test

```bash
python test_processor.py
```

This splits a small sample text into chunks and prints them to the terminal.

## How It Works

1. **Extraction:** `extract_text_from_pdf()` reads each page of the PDF and combines the text into one string.
2. **Chunking:** `split_text_into_chunks()` divides the text into fixed-size pieces with overlap, so information near a chunk boundary stays connected to its surrounding context.
3. **Display:** Streamlit shows the statistics, full text, and chunks.

## Author

**N N SAI SREYA**
