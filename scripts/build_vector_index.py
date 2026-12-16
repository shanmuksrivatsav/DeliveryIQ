
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config import (
    DOCUMENTS_DIR,
    FAISS_INDEX_DIR,
    EMBEDDING_MODEL
)

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# --------------------------------------------------
# 1. Load PDF documents
# --------------------------------------------------

print("Loading QuickDrop knowledge documents...\n")

documents = []

pdf_files = sorted(DOCUMENTS_DIR.glob("*.pdf"))

if not pdf_files:
    raise FileNotFoundError("No PDF documents found.")

for pdf_file in pdf_files:

    loader = PyPDFLoader(str(pdf_file))

    pages = loader.load()

    for page in pages:

        page.metadata["source"] = pdf_file.name

        page.metadata["page_number"] = (
            page.metadata.get("page", 0) + 1
        )

    documents.extend(pages)

    print(
        f"Loaded: {pdf_file.name} "
        f"| Pages: {len(pages)}"
    )

print(f"\nTotal documents: {len(pdf_files)}")
print(f"Total pages: {len(documents)}")

# --------------------------------------------------
# 2. Split documents into chunks
# --------------------------------------------------

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
    separators=["\n\n", "\n", ". ", " ", ""]
)

chunks = text_splitter.split_documents(documents)

chunks = [
    chunk for chunk in chunks
    if chunk.page_content.strip()
]

if not chunks:
    raise ValueError("No text extracted from PDFs.")

print(f"\nTotal text chunks: {len(chunks)}")

# --------------------------------------------------
# 3. Initialize embedding model
# --------------------------------------------------

print("\nLoading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL,
    model_kwargs={
        "device": "cpu"
    },
    encode_kwargs={
        "normalize_embeddings": True
    }
)

print("Embedding model loaded successfully.")

# --------------------------------------------------
# 4. Create FAISS vector store
# --------------------------------------------------

print("\nGenerating embeddings and FAISS index...")

vector_store = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

print("FAISS index created successfully.")

print(
    f"Total indexed vectors: "
    f"{vector_store.index.ntotal}"
)

print(
    f"Embedding dimensions: "
    f"{vector_store.index.d}"
)

# --------------------------------------------------
# 5. Save FAISS index
# --------------------------------------------------

FAISS_INDEX_DIR.mkdir(
    parents=True,
    exist_ok=True
)

vector_store.save_local(
    str(FAISS_INDEX_DIR)
)

print(f"\nFAISS index saved to: {FAISS_INDEX_DIR}")

# --------------------------------------------------
# 6. Test semantic retrieval
# --------------------------------------------------

question = "What is the delivery SLA at QuickDrop?"

results = vector_store.similarity_search(
    question,
    k=3
)

print("\nTesting semantic retrieval")

print(f"\nQuestion: {question}")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")

    print(
        f"Source: {result.metadata['source']}"
    )

    print(
        f"Page: {result.metadata['page_number']}"
    )

    print(result.page_content)

    print("-" * 60)

print("\nVector index creation completed successfully.")
