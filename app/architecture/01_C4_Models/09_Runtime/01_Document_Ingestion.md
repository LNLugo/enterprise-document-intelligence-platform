# Enterprise Document Intelligence Platform (EDIP)

# Runtime Architecture

## Document Ingestion Workflow

| Property | Value |
|----------|-------|
| Document ID | RT-001 |
| Version | 1.0 |
| Status | Approved |
| Phase | Phase 1 |
| Owner | Chief Architect |

---

# Purpose

This document describes the end-to-end runtime workflow for document ingestion.

The objective is to demonstrate how a document moves through EDIP from upload to searchable enterprise knowledge.

---

# Business Scenario

A business user uploads a document through the Web Portal.

The document becomes:

- Stored
- Parsed
- Classified
- Indexed
- Searchable
- Governed
- Auditable

---

# Runtime Sequence

```text
Business User
      │
      ▼
Web Portal
      │
      ▼
Enterprise AI Gateway
      │
      ▼
Document Platform
      │
      ├──────────► Upload Service
      │
      ├──────────► Metadata Service
      │
      ├──────────► Storage Service
      │
      ▼
MinIO
      │
      ▼
DocumentUploaded Event
      │
      ▼
Retrieval Platform
      │
      ├──────────► Chunking Service
      │
      ├──────────► Embedding Service
      │
      ├──────────► Hybrid Index Builder
      │
      ▼
Qdrant
      │
      ▼
EmbeddingCreated Event
      │
      ▼
Governance Platform
      │
      ├──────────► Audit
      │
      ├──────────► Inventory
      │
      ▼
Platform Ready
```

---

# Detailed Workflow

## Step 1

User uploads document.

```
POST /documents
```

---

## Step 2

Gateway authenticates request.

Checks:

- JWT
- RBAC
- Tenant

---

## Step 3

Document Platform validates upload.

Checks:

- File size
- Supported format
- Virus scan
- Duplicate detection

---

## Step 4

Storage Service saves original file.

Target

MinIO

Output

Document ID

---

## Step 5

Metadata extracted.

Examples

- Title
- Author
- Pages
- MIME Type
- Language
- Created Date

Stored in PostgreSQL.

---

## Step 6

DocumentUploaded event published.

---

## Step 7

Retrieval Platform receives event.

---

## Step 8

Document parsed.

Parser

Docling

Extracts

- Text
- Tables
- Images
- Layout
- Figures

---

## Step 9

Chunking Service creates retrieval units.

Chunk types

- Paragraph
- Table
- Figure
- Caption
- Section

---

## Step 10

Embedding Service generates embeddings.

Supported Models

- ColQwen2
- BGE
- Future embedding models

---

## Step 11

Hybrid indexes updated.

Stores

- Vector index
- Lexical index
- Metadata references

---

## Step 12

EmbeddingCreated event published.

---

## Step 13

Governance Platform records:

- AI Inventory
- Audit
- Classification
- Processing History

---

## Step 14

Platform reports success.

Document is now searchable.

---

# Runtime Events

| Event | Publisher | Consumer |
|--------|-----------|----------|
| DocumentUploaded | Document Platform | Retrieval Platform |
| EmbeddingCreated | Retrieval Platform | Governance Platform |
| AuditRecorded | Governance Platform | Observability Platform |

---

# Error Handling

## Upload Failure

Return HTTP 400

No document stored.

---

## Storage Failure

Retry

Three attempts

---

## Parsing Failure

Status

PARTIAL

Allow manual review.

---

## Embedding Failure

Retry

Exponential backoff

---

## Governance Failure

Raise alert

Prevent publication.

---

# Observability

Every workflow emits:

- Correlation ID
- Trace ID
- Upload Duration
- Parsing Duration
- Chunk Count
- Embedding Duration
- Storage Latency
- Total Processing Time

---

# Security

- TLS
- RBAC
- Virus Scanning
- Encryption at Rest
- Audit Logging

---

# Success Criteria

Document becomes:

- Stored
- Searchable
- Governed
- Auditable
- Available for AI Retrieval

---

# Related Documents

- C4-L3-DOC-001
- C4-L3-RET-001
- OPS-OBS-001
- DDD-002

---

# Next Runtime

02_RAG_Query.md