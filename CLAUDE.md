# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

**Cbot** is a RAG (Retrieval-Augmented Generation) ETL pipeline chatbot. It scrapes Wikipedia, chunks and embeds the text into ChromaDB, then serves a Streamlit chatbot that answers questions grounded in that data.

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your OPENAI_API_KEY
```

## Commands

```bash
# Run the ETL pipeline (scrape → chunk → embed → store)
python run_etl.py --urls "https://en.wikipedia.org/wiki/Artificial_intelligence"

# Add more Wikipedia articles to the same store
python run_etl.py --urls "https://en.wikipedia.org/wiki/Machine_learning" "https://en.wikipedia.org/wiki/Neural_network"

# Launch the chatbot UI
streamlit run app.py
```

## Architecture

```
run_etl.py
  └── etl/scraper.py      # requests + BeautifulSoup → clean text + metadata
  └── etl/chunker.py      # LangChain RecursiveCharacterTextSplitter → Document objects
  └── etl/embedder.py     # OpenAIEmbeddings + ChromaDB persist (deduplicates by content hash)

app.py (Streamlit)
  └── chatbot/rag_chain.py  # Chroma retriever → RetrievalQA chain (ChatOpenAI gpt-4o-mini)
```

All tuneable constants (chunk size, model names, DB path, top-k) live in `config.py`.

The ChromaDB store persists to `./chroma_db/` (gitignored). Re-running `run_etl.py` on already-ingested URLs is safe — duplicates are detected by MD5 hash and skipped.

## Key Config (`config.py`)

| Constant | Default | Purpose |
|---|---|---|
| `CHUNK_SIZE` | 500 | Characters per chunk |
| `CHUNK_OVERLAP` | 50 | Overlap between chunks |
| `EMBEDDING_MODEL` | `text-embedding-3-small` | OpenAI embedding model |
| `CHAT_MODEL` | `gpt-4o-mini` | OpenAI chat model |
| `TOP_K` | 4 | Retrieved chunks per query |
