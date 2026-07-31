# Enterprise Document Intelligence Platform (EDIP)

# C4 Level 3 – Component Diagram

## Retrieval Platform

| Property | Value |
|----------|-------|
| Document ID | C4-L3-RET-001 |
| Version | 1.0 |
| Status | Approved |
| Phase | Phase 1 |
| Owner | Chief Architect |

---

# Purpose

The Retrieval Platform transforms enterprise documents into searchable knowledge and provides fast, accurate, evidence-based retrieval for AI applications.

It is the authoritative owner of:

- Chunks
- Embeddings
- Search Indexes
- Citations
- Retrieval Pipelines

No other platform owns these artifacts.

---

# Responsibilities

- Document Chunking
- Embedding Generation
- Hybrid Search
- Semantic Search
- Lexical Search (BM25)
- Multi-vector Retrieval
- Late Interaction Retrieval
- Reranking
- Citation Generation
- Search Analytics

---

# Component Diagram

```text
                              Retrieval Platform

                         +-----------------------------+
                         |      API Controller         |
                         +--------------+--------------+
                                        |
                                        v
                         +-----------------------------+
                         |    Retrieval Service        |
                         +--------------+--------------+
                                        |
      +----------------+----------------+----------------+----------------+
      |                |                |                |                |
      v                v                v                v                v
+-------------+ +--------------+ +---------------+ +---------------+ +--------------+
| Chunking    | | Embedding    | | Hybrid Search | | Reranker      | | Citation     |
| Service     | | Service      | | Service       | | Service       | | Service      |
+------+------+ +------+-------+ +------+--------+ +------+--------+ +------+-------+
       |               |                |                 |                 |
       +---------------+----------------+-----------------+-----------------+
                                       |
                                       v
                           +---------------------------+
                           | Search Repository         |
                           +-------------+-------------+
                                         |
                     +-------------------+-------------------+
                     |                                       |
                     v                                       v
                Qdrant Vector DB                    PostgreSQL Metadata
```

---

# Internal Components

## API Controller

Responsibilities

- REST endpoints
- Authentication
- Request validation
- Response formatting

---

## Retrieval Service

Responsibilities

- Orchestrates retrieval workflow
- Coordinates search pipeline
- Aggregates search results
- Publishes retrieval metrics

---

## Chunking Service

Responsibilities

- Text chunking
- Layout-aware chunking
- Table chunking
- Image region chunking
- Page segmentation

Input

Parsed document from Document Platform

Output

Chunks

---

## Embedding Service

Responsibilities

- Generate embeddings
- Batch embedding
- Embedding versioning
- Re-indexing

Supported Models

- ColQwen2
- BGE
- Future models

---

## Hybrid Search Service

Responsibilities

- BM25
- Vector Search
- Multi-vector Search
- Score Fusion

---

## Reranker Service

Responsibilities

- Cross-encoder reranking
- Confidence scoring
- Result ordering

---

## Citation Service

Responsibilities

- Page references
- Bounding boxes
- Evidence extraction
- Citation formatting

---

## Search Repository

Responsibilities

Persistence abstraction

Owns

- Vector collections
- Search metadata

---

# Retrieval Pipeline

```text
Document

↓

Chunking

↓

Embeddings

↓

Vector Index

↓

Hybrid Search

↓

Late Interaction

↓

Reranker

↓

Citation Builder

↓

Top K Results
```

---

# Public APIs

## Search

```
POST /search
```

---

## Retrieve

```
POST /retrieve
```

---

## Similar Documents

```
POST /similar
```

---

## Reindex

```
POST /reindex
```

---

## Citations

```
GET /citations/{id}
```

---

# Domain Events

Publishes

```
EmbeddingCreated

IndexUpdated

SearchCompleted

CitationGenerated

ReindexCompleted
```

Consumes

```
DocumentUploaded

DocumentUpdated

DocumentDeleted
```

---

# Data Ownership

| Entity | Owner |
|----------|------|
| Chunk | Retrieval Platform |
| Embedding | Retrieval Platform |
| Citation | Retrieval Platform |
| Search Index | Retrieval Platform |
| Retrieval Metrics | Retrieval Platform |

---

# External Dependencies

Consumes

- Document Platform
- AI Platform (optional embedding provider)

Publishes

- Artificial Intelligence
- Platform Operations

---

# Search Strategy

The Retrieval Platform supports multiple retrieval techniques.

| Strategy | Status |
|-----------|--------|
| BM25 | Supported |
| Dense Vector Search | Supported |
| Hybrid Search | Supported |
| Multi-vector Retrieval | Supported |
| Late Interaction (ColQwen2) | Supported |
| Cross-Encoder Reranking | Supported |

---

# Security

Authentication

Enterprise Identity

Authorization

RBAC

Encryption

TLS

Index Encryption

Audit

Every search request is auditable.

---

# Quality Attributes

Availability

High

Latency

Target < 2 seconds

Scalability

Horizontal

Observability

OpenTelemetry

Reliability

High

---

# Traceability

| Requirement | Component |
|-------------|-----------|
| FR-006 | Chunking Service |
| FR-007 | Embedding Service |
| FR-008 | Hybrid Search Service |
| FR-009 | Citation Service |

---

# Related Documents

- C4 Level 2 – Container Diagram
- DDD-001 Domain Overview
- DDD-002 Bounded Contexts
- DDD-003 Context Map
- C4-L3-DOC-001

---

# Exit Criteria

This component diagram is complete when:

- Retrieval pipeline is defined.
- Search strategies are documented.
- APIs are identified.
- Events are defined.
- Data ownership is documented.
- Traceability is complete.

---

# Next Component Diagram

05_Component_AI.md