import argparse
from etl.scraper import scrape_multiple
from etl.chunker import chunk_documents
from etl.embedder import ingest


def main():
    parser = argparse.ArgumentParser(description="ETL pipeline: scrape Wikipedia → embed → store in ChromaDB")
    parser.add_argument(
        "--urls",
        nargs="+",
        required=True,
        metavar="URL",
        help="One or more Wikipedia URLs to scrape",
    )
    args = parser.parse_args()

    print("=== EXTRACT ===")
    docs = scrape_multiple(args.urls)

    print("\n=== TRANSFORM ===")
    chunks = chunk_documents(docs)
    print(f"  → {len(docs)} page(s) split into {len(chunks)} chunks")

    print("\n=== LOAD ===")
    ingest(chunks)

    print("\nDone. ChromaDB is ready.")


if __name__ == "__main__":
    main()
