# LangChain Training

Three progressively more advanced LangChain examples, built while learning
the framework's core concepts: prompt chains, tool-calling agents, and
retrieval-augmented generation (RAG).

Runs entirely against local models via [Ollama](https://ollama.com) by
default — no API key needed to try it. Each example also has a commented-out
OpenAI variant if you'd rather use a hosted model.

## Examples

| File | What it demonstrates |
|---|---|
| [`examples/01_basic_chain.py`](examples/01_basic_chain.py) | The fundamental LangChain building block: `PromptTemplate \| LLM` composed with LCEL. |
| [`examples/02_agent_with_tool.py`](examples/02_agent_with_tool.py) | A tool-calling agent that decides, at runtime, whether to call a calculator or word-count tool before answering. |
| [`examples/03_simple_rag.py`](examples/03_simple_rag.py) | A full RAG pipeline: chunk documents → embed into a FAISS vector store → retrieve relevant chunks → generate an answer grounded in that context. |

## Setup

```bash
# Install dependencies (uses uv, but pip works too)
uv sync

# Pull the local models used by the examples
ollama pull gemma3:270m
ollama pull llama3.1
ollama pull nomic-embed-text

cp .env.example .env   # only needed if you switch to OpenAI
```

## Run

```bash
uv run examples/01_basic_chain.py
uv run examples/02_agent_with_tool.py
uv run examples/03_simple_rag.py
```

## Notes

- `01_basic_chain.py` uses `gemma3:270m` (tiny, fast, fine for a single
  prompt→response chain).
- `02_agent_with_tool.py` and `03_simple_rag.py` use `llama3.1` — tool
  calling and RAG synthesis need a more capable model than `gemma3:270m`
  reliably supports.
- Swap any `ChatOllama(...)` line for the commented-out `ChatOpenAI(...)`
  line (and set `OPENAI_API_KEY` in `.env`) to run against a hosted model
  instead.
# Langchain-training
