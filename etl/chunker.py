from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_documents(docs: list[dict]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    all_chunks = []
    for doc in docs:
        chunks = splitter.split_text(doc["text"])
        for chunk in chunks:
            all_chunks.append(
                Document(
                    page_content=chunk,
                    metadata={"title": doc["title"], "source": doc["url"]},
                )
            )

    return all_chunks
