# Bring Books to Life 🎭

The Week 2 project for **Agentic AI for Developers**. Chat with a character from a book —
they stay **in character**, answer **grounded in the text** (Agentic RAG), and **remember**
your conversation.

Built with **LangGraph** + **Groq** (free tier). Embeddings are **local & free** (fastembed) —
Groq has no embeddings API, so retrieval runs entirely on your machine. Ships with a
public-domain **Sherlock Holmes** source. The app also includes a **Charlie Chaplin** persona;
upload a `.txt` source for him before starting a chat. Uploads ground that character's replies
in the provided text. Add other characters by defining a `Persona` in `personas.py`.

## What it demonstrates (Week 2 skills)
- **Agentic RAG** — the agent *decides when* to search the book (a retrieval tool), not a fixed pipeline
- **Just-enough RAG** — chunk → embed → FAISS vector store → top-k retrieval
- **Memory** — a LangGraph checkpointer (thread per session) so it remembers earlier turns
- **Grounding guardrail** — every turn retrieves source passages first; low-similarity
  queries are blocked, and factual answers are restricted to the retrieved evidence

## Setup
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env      # then paste your free Groq key from https://console.groq.com/keys
```

## Run
```bash
python test_offline.py    # RAG sanity check (no key; first run downloads a small embed model)

python run.py --demo      # scripted 4-turn convo — shows retrieval + memory
python run.py sherlock -v # interactive Sherlock chat; -v shows book searches
streamlit run app.py      # the chat UI (with a book uploader)
```

## Files
| File | Role |
|------|------|
| `sources/` | The book(s) — plain text. Ships with public-domain Sherlock Holmes. |
| `personas.py` | Character definitions (name, source, voice); default is Charlie Chaplin |
| `rag.py` | Chunk + embed (local fastembed) + FAISS retriever |
| `tools.py` | The `search_book` tool the agent calls (Agentic RAG) |
| `agent.py` | LangGraph ReAct agent on Groq + memory (`BookChat`) |
| `run.py` | CLI (interactive + `--demo`) |
| `app.py` | Streamlit chat UI |
| `test_offline.py` | Offline RAG/tool tests |

## Notes
- **Embeddings are local** (fastembed, ONNX) — no embedding key, runs offline after the one-time model download.
- Retrieval uses a cosine similarity floor of `0.35` (`DEFAULT_MIN_SCORE` in `rag.py`).
  Tune this threshold for a different embedding model or source; too high can reject
  valid questions, while too low can admit unrelated passages. The guardrail reduces
  unsupported answers but cannot guarantee that a language model never overstates evidence.
- Swap the book by uploading a `.txt` in the UI, or add a `Persona` in `personas.py`.
