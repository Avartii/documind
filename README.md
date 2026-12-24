# DocuMind

A support assistant that will answer questions from a company's own documents, with source citations.

**Status: in progress.** The API and the LLM client work today. Document search is next.

## Progress

| Part | State |
|---|---|
| FastAPI service with typed requests and responses | Done |
| LLM client: timeout, retries, clear errors, token and time tracking | Done |
| `POST /ask` endpoint | Done |
| Upload documents, split into chunks, create embeddings | Planned |
| Vector search with PostgreSQL and pgvector | Planned |
| Answers with source citations | Planned |
| React chat interface | Planned |

## Target design

Solid arrows work today. Dotted arrows are planned.

```mermaid
flowchart LR
    U[React chat] -.-> A[FastAPI]
    A --> L[LLM client]
    L --> M[Any OpenAI-compatible model]
    A -.-> R[Retriever]
    R -.-> P[(PostgreSQL + pgvector)]
    D[Documents] -.-> C[Chunk and embed] -.-> P
```

## Run it

Needs Python 3.10 or newer.

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env          # then add your API key
fastapi dev app/main.py       # docs at http://127.0.0.1:8000/docs
```

```bash
curl -X POST http://127.0.0.1:8000/ask -H "Content-Type: application/json" -d '{"question": "What is an API?"}'
```

## API

| Method | Path | Returns |
|---|---|---|
| GET | `/health` | Service status |
| POST | `/ask` | Answer, model, token counts and response time |
| POST | `/echo` | The message sent, for testing |

`/ask` returns 422 for an empty question, 502 if the model call fails and 503 if a setting is missing.

## Test

```bash
pip install -r requirements-dev.txt
python -m pytest
```

The tests use a fake model, so they need no API key.
