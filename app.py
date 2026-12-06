
import streamlit as st

from document_processor import (
    extract_text_from_pdf,
    split_text_into_chunks
)

# Page configuration
st.set_page_config(
    page_title="DocuMind",
    page_icon="📚",
    layout="wide"
)

# Application heading
st.title("📚 DocuMind")
st.subheader("AI-Powered Document Question Answering System")

st.write(
    "Upload a PDF document and DocuMind will "
    "extract its content and prepare it for question answering."
)

# PDF uploader
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF uploaded successfully!")

    if st.button("Process Document"):

        with st.spinner("Extracting document text..."):

            extracted_text = extract_text_from_pdf(
                uploaded_file
            )

            if not extracted_text.strip():
                st.error(
                    "No readable text found in this PDF. "
                    "It may be a scanned document."
                )

            else:

                chunks = split_text_into_chunks(
                    extracted_text
                )

                st.success("Document processed successfully!")

                # Display document statistics
                col1, col2 = st.columns(2)

                col1.metric(
                    "Total Characters",
                    len(extracted_text)
                )

                col2.metric(
                    "Total Chunks",
                    len(chunks)
                )

                # Display extracted text
                with st.expander("View Extracted Text"):
                    st.text(extracted_text)

                # Display chunks
                with st.expander("View Document Chunks"):

                    for index, chunk in enumerate(chunks, start=1):

                        st.markdown(f"**Chunk {index}**")
                        st.write(chunk)
                        st.divider()
