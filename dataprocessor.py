from pdf_reader import read_pdf
from chunker import chunker_page
from embedder import embedder_text
from vectorStore import vector_data 
from typing import List

pdf_path="./resources/Employee_Onboarding_Guide.pdf"

def process_pdf():
    pages = read_pdf(pdf_path)
    print(f"Read {len(pages)} pages from the PDF.")
    print("First page content preview:", pages[0])  # Print first 200 characters of the first page
    chunks = chunker_page(pages)
    print("Total chunks created:", len(chunks), "\n First chunk preview: \n", chunks[0])  # Print first 200 characters of the first chunk
    embeddings = embedder_text(chunks)
    vector_data(chunks, embeddings, namespace="")

if __name__ == "__main__":
    process_pdf()