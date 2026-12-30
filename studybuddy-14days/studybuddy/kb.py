
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

PERSIST_DIRECTORY = "./chroma_db"
COLLECTION_NAME = "studybuddy"


def split_docs(docs):
    """Split documents into smaller overlapping chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    return splitter.split_documents(docs)


def get_embeddings():
    """Load local embedding model."""

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def build_index():
    """Create Chroma index and add documents only once."""

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )

    # Check whether the collection is empty
    if not store.get(limit=1)["ids"]:

        from studybuddy.loaders import load_all

        docs = load_all("data")
        chunks = split_docs(docs)

        store.add_documents(chunks)

        print("Documents added to Chroma:", len(chunks))

    else:
        print("Chroma index already exists. No duplicate documents added.")

    return store


def get_retriever(k=4, search_type="similarity"):
    """Return a retriever for semantic search."""

    store = build_index()

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )
