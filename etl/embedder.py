import hashlib
from dotenv import load_dotenv
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from config import EMBEDDING_MODEL, CHROMA_PERSIST_DIR, CHROMA_COLLECTION

load_dotenv()


def _doc_id(doc: Document) -> str:
    content = doc.metadata.get("source", "") + doc.page_content
    return hashlib.md5(content.encode()).hexdigest()


def load_vectorstore() -> Chroma:
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    return Chroma(
        collection_name=CHROMA_COLLECTION,
        embedding_function=embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
    )


def ingest(documents: list[Document]) -> Chroma:
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    ids = [_doc_id(doc) for doc in documents]

    vectorstore = Chroma(
        collection_name=CHROMA_COLLECTION,
        embedding_function=embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
    )

    existing_ids = set(vectorstore._collection.get()["ids"])
    new_docs = [doc for doc, id_ in zip(documents, ids) if id_ not in existing_ids]
    new_ids = [id_ for id_ in ids if id_ not in existing_ids]

    if new_docs:
        vectorstore.add_documents(new_docs, ids=new_ids)
        print(f"  → Added {len(new_docs)} new chunks ({len(documents) - len(new_docs)} duplicates skipped)")
    else:
        print("  → All chunks already in store, nothing added")

    return vectorstore
