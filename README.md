# Enterprise Document Intelligence Platform (EDIP)

> A production-grade Enterprise Retrieval-Augmented Generation (RAG) platform for ingesting, indexing, searching, and reasoning over enterprise documents.

---

## Overview

The **Enterprise Document Intelligence Platform (EDIP)** demonstrates how modern enterprise AI systems are designed, built, and operated.

Unlike a simple "Chat with PDF" application, EDIP follows production engineering practices including:

- Modular architecture
- Enterprise document ingestion
- Semantic search
- Retrieval-Augmented Generation (RAG)
- AI evaluation
- Observability
- Experiment tracking
- Production deployment

This project is being developed incrementally through a series of engineering sprints, with each sprint introducing new capabilities while maintaining production-quality code.

---

# Architecture

```text
                        Enterprise Documents
                                │
                                ▼
                      Document Ingestion Pipeline
                                │
               ┌────────────────┴────────────────┐
               │                                 │
        Metadata Extraction              Document Chunking
               │                                 │
               └────────────────┬────────────────┘
                                ▼
                        Embedding Service
                                │
                                ▼
                         Vector Database
                                │
                                ▼
                     Retrieval Orchestration
                                │
                                ▼
                      Prompt Construction
                                │
                                ▼
                          Large Language Model
                                │
                                ▼
                       Response Generation
                                │
        ┌───────────────────────┼────────────────────────┐
        │                       │                        │
   Evaluation             Observability          Experiment Tracking
```

---

# Technology Stack

| Layer | Technology |
|--------|------------|
| Language | Python 3.13 |
| Package Manager | uv |
| LLM | OpenAI GPT-5 |
| Embeddings | text-embedding-3-large |
| Framework | LangChain |
| Vector Database | Chroma |
| UI | Streamlit |
| API | FastAPI *(planned)* |
| Evaluation | Ragas *(planned)* |
| Observability | LangSmith *(planned)* |
| Experiment Tracking | MLflow *(planned)* |
| Testing | Pytest |
| Linting | Ruff *(planned)* |
| CI/CD | GitHub Actions *(planned)* |

---

# Current Features

- Project configuration using Pydantic Settings
- Environment variable management
- Structured logging with Loguru
- Modern Python project layout
- Git version control
- Production-ready project structure

---

# Project Structure

```text
edip-rag/
│
├── app/
│   ├── config/
│   ├── evaluation/
│   ├── generation/
│   ├── ingestion/
│   ├── retrieval/
│   ├── ui/
│   ├── utils/
│   └── main.py
│
├── data/
│
├── docs/
│
├── logs/
│
├── prompts/
│
├── scripts/
│
├── tests/
│
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# Getting Started

## Clone the repository

```bash
git clone https://github.com/<your-username>/edip-rag.git
cd edip-rag
```

## Create the virtual environment

```bash
uv venv
```

Activate the environment:

### Windows

```powershell
.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
uv sync
```

## Configure environment variables

Create a `.env` file:

```text
OPENAI_API_KEY=your_api_key_here
```

## Run the application

```bash
python -m app.main
```

---

# Development Roadmap

## Sprint 1 ✅

- Project initialization
- Configuration management
- Logging
- Git repository
- Environment setup

---

## Sprint 2

- PDF ingestion
- Metadata extraction
- Recursive chunking
- Embedding generation
- Chroma indexing

---

## Sprint 3

- Semantic retrieval
- Prompt construction
- GPT response generation
- Source citations

---

## Sprint 4

- Retrieval evaluation
- Ragas metrics
- Benchmark datasets

---

## Sprint 5

- Observability
- LangSmith tracing
- Cost tracking
- Latency metrics

---

## Sprint 6

- FastAPI backend
- Streamlit UI
- Docker deployment

---

## Sprint 7

- Hybrid search
- Re-ranking
- Production optimization

---

## Sprint 8

- Agentic RAG
- Multi-step reasoning
- Tool calling
- Workflow orchestration

---

# Engineering Principles

This project emphasizes:

- Modular architecture
- Clean code
- Dependency injection
- Configuration over hardcoding
- Testability
- Observability
- Reproducibility
- Production readiness

---

# Future Enhancements

- Hybrid Search
- BM25 Retrieval
- Cross-Encoder Re-ranking
- Knowledge Graph Integration
- Multi-Agent Retrieval
- Azure AI Search
- Pinecone Support
- PostgreSQL pgvector
- Kubernetes Deployment
- Authentication & Authorization
- Enterprise Monitoring

---

# Learning Objectives

This project demonstrates practical experience with:

- Retrieval-Augmented Generation (RAG)
- Vector databases
- Embedding models
- Prompt engineering
- AI evaluation
- Enterprise architecture
- MLOps
- LLM observability
- Production AI engineering

---

# License

This project is licensed under the MIT License.

---

# Author

**Lou Ney**

Enterprise AI & Solution Architect

Building production-grade AI systems, enterprise architectures, and modern data platforms.