
from document_processor import split_text_into_chunks

sample_text = """
Python is a programming language.
It is widely used in artificial intelligence.
RAG stands for Retrieval Augmented Generation.
It helps LLMs answer questions using external documents.
"""

chunks = split_text_into_chunks(sample_text, chunk_size=80, overlap=20)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)
