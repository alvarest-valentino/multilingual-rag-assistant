# Multilingual Knowledge Assistant

A multilingual question-answering application for international students who need to find information in Chinese university documents.

The project explores retrieval-augmented generation (RAG) for answering questions in Indonesian, Chinese and English, with references to the original documents.

## Project Status

**Under development | Version 0.1.0**

The FastAPI backend currently supports request validation, language normalization and structured responses.

The chat endpoint returns a placeholder response. Document retrieval and answer generation are still under development.

## Motivation

International students often need to consult university regulations and campus service documents written in Chinese. Relevant information may be distributed across several documents, making it difficult to locate and verify specific instructions.

This project aims to help students ask questions in their preferred language and inspect the original passages supporting each answer.

An example question in Indonesian is:

> Bagaimana cara melaporkan kerusakan fasilitas asrama?

The intended application will retrieve relevant instructions from Chinese university documents and provide an Indonesian answer with traceable references.

## Supported Languages

| Language | Code |
| --- | --- |
| Indonesian | `id` |
| Chinese | `zh` |
| English | `en` |

Language codes are case-insensitive. Surrounding whitespace is removed before validation.

## Features

### Implemented

- FastAPI backend
- Application health endpoint
- Structured request and response schemas
- Multilingual question input
- Language code normalization
- Invalid request handling
- Automated schema and HTTP endpoint tests

### Planned

- Local document ingestion and text normalization
- Passage splitting and source metadata preservation
- BM25 lexical retrieval
- Multilingual dense retrieval
- Retrieval evaluation using Recall@5 and MRR@5
- Evidence-based answer generation
- Source citation validation
- Insufficient-evidence handling
- Minimal user interface

## Technology Stack

| Component | Technology | Status |
| --- | --- | --- |
| Programming language | Python 3.12 | Implemented |
| Backend | FastAPI | Implemented |
| ASGI server | Uvicorn | Implemented |
| Data validation | Pydantic | Implemented |
| Automated testing | pytest | Implemented |
| Lexical retrieval | BM25 | Planned |
| Dense retrieval | Multilingual embeddings | Planned |
| Answer generation | LLM API | Planned |

## Getting Started

### Prerequisites

- Python 3.12
- Git
- Conda or a Python virtual environment

### Clone the repository

```bash
git clone https://github.com/alvarest-valentino/multilingual-rag-assistant.git
cd multilingual-rag-assistant
```

### Create a Conda environment

```bash
conda create -n rag-assistant python=3.12 -y
conda activate rag-assistant
```

### Install dependencies

For local development and testing:

```bash
python -m pip install -r requirements-dev.txt
```

For application runtime only:

```bash
python -m pip install -r requirements.txt
```

### Start the application

```bash
python -m uvicorn app.main:app --reload
```

The application runs at:

- API: <http://127.0.0.1:8000>
- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

## API Reference

### GET /health

Returns the application status and version.

```bash
curl http://127.0.0.1:8000/health
```

Example response:

```json
{
  "status": "ok",
  "version": "0.1.0"
}
```

### POST /chat

Accepts a question and the requested answer language.

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Where is the library?",
    "answer_language": " EN "
  }'
```

Current response:

```json
{
  "answer": "Retrieval is not implemented yet.",
  "answer_language": "en",
  "sources": []
}
```

The placeholder text is currently fixed in English. The language field reflects the normalized requested language.

### Request validation

| Field | Requirements |
| --- | --- |
| `question` | Required, non-empty string containing at least one non-whitespace character |
| `answer_language` | Required, one of `id`, `zh` or `en` after normalization |

### HTTP status codes

| Status | Meaning |
| --- | --- |
| 200 | Successful request |
| 404 | Unknown endpoint |
| 405 | Unsupported HTTP method |
| 422 | Request validation failed |

## Testing

Run the complete test suite:

```bash
python -m pytest -v
```

Run individual test modules:

```bash
python -m pytest tests/test_health.py -v
python -m pytest tests/test_schemas.py -v
python -m pytest tests/test_chat.py -v
```

Check installed dependency compatibility:

```bash
python -m pip check
```

The current test suite runs locally without external API credentials.

## Project Structure

```text
multilingual-rag-assistant/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
├── tests/
│   ├── test_health.py
│   ├── test_schemas.py
│   └── test_chat.py
├── docs/
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## Evaluation Plan

The retrieval methods will be evaluated against the same document collection using 30 manually labelled questions across Indonesian, Chinese and English.

Planned evaluation metrics include:

- Recall@5
- Mean Reciprocal Rank at 5 (MRR@5)
- Answer correctness
- Citation correctness
- Appropriate abstention
- Response latency

Evaluation results will be published after the experiments are completed.

## Data and Privacy

Development will initially use clearly labelled synthetic documents. Public university documents may be included where permitted.

Private student records, confidential administrative documents and API credentials are excluded from the repository.

## Disclaimer

This is an independent student project developed for educational and portfolio purposes.

It is not affiliated with or endorsed by Xidian University. Generated answers should not be treated as official university policy or administrative advice.
