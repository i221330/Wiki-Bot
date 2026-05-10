# Wiki-Bot 🤖

A production-ready RAG (Retrieval-Augmented Generation) chatbot that answers questions grounded in Wikipedia articles. Built with LangChain, OpenAI embeddings, ChromaDB, and Streamlit.

## Features

- **Web Scraping**: Extract clean text from Wikipedia articles using BeautifulSoup
- **Intelligent Chunking**: RecursiveCharacterTextSplitter respects paragraph boundaries for better context
- **Deduplication**: MD5-based content hashing prevents duplicate embeddings
- **Vector Storage**: ChromaDB persists embeddings with efficient retrieval
- **Grounded Answers**: GPT-4o-mini with retrieval-augmented generation prevents hallucinations
- **Citation Support**: Every answer includes sources and relevant excerpts
- **Multi-turn Conversations**: Streamlit UI with conversation history

## Quick Start

### 1. Setup

```bash
git clone https://github.com/i221330/Wiki-Bot.git
cd Wiki-Bot
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

### 2. Configure

Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=sk-your-api-key-here
```

### 3. Load Wikipedia Articles

Scrape and embed Wikipedia articles into ChromaDB:

```bash
python run_etl.py --urls \
  "https://en.wikipedia.org/wiki/Artificial_intelligence" \
  "https://en.wikipedia.org/wiki/Machine_learning" \
  "https://en.wikipedia.org/wiki/Neural_network"
```

You can add more articles anytime—duplicates are automatically skipped.

### 4. Run the Chatbot

```bash
streamlit run app.py
```

Open http://localhost:8501 and start asking questions!

## Architecture

```
Wiki-Bot/
├── run_etl.py              # Main ETL pipeline runner
├── etl/
│   ├── scraper.py          # Wikipedia scraper
│   ├── chunker.py          # Text splitter
│   └── embedder.py         # Embedding + ChromaDB storage
├── app.py                  # Streamlit UI
├── chatbot/
│   └── rag_chain.py        # RAG chain implementation
├── config.py               # Tuneable constants
└── requirements.txt        # Python dependencies
```

### Data Flow

```
Wikipedia URL → Scraper → Clean Text → Chunker → Embedder → ChromaDB
                                                      ↓
                                                  Vectorstore
                                                      ↓
Query → Retriever → Top-K Chunks → LLM → Grounded Answer + Sources
```

## Configuration

All constants are in `config.py`:

| Setting | Default | Purpose |
|---------|---------|---------|
| `CHUNK_SIZE` | 500 | Characters per chunk |
| `CHUNK_OVERLAP` | 50 | Overlap between chunks |
| `EMBEDDING_MODEL` | text-embedding-3-small | OpenAI embeddings |
| `CHAT_MODEL` | gpt-4o-mini | OpenAI chat model |
| `TOP_K` | 4 | Chunks retrieved per query |

## Example Usage

```bash
# Single article
python run_etl.py --urls "https://en.wikipedia.org/wiki/Python_(programming_language)"

# Multiple articles at once
python run_etl.py --urls "url1" "url2" "url3"

# Add more articles to existing store
python run_etl.py --urls "https://en.wikipedia.org/wiki/Quantum_computing"
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `OPENAI_API_KEY not found` | Run `cp .env.example .env` and add your key |
| `ModuleNotFoundError` | Activate venv: `source venv/bin/activate` |
| ChromaDB connection error | Delete `chroma_db/` folder and re-run ETL |
| Slow embeddings | Use `text-embedding-3-small` (already default) |

## Technologies

- **Web Scraping**: requests, BeautifulSoup4
- **NLP & RAG**: LangChain, OpenAI API
- **Vector DB**: ChromaDB
- **UI**: Streamlit
- **Embeddings**: text-embedding-3-small

## License

MIT

## Author

Muhammad Ibrahim
