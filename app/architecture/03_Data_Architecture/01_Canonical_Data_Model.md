# Enterprise Document Intelligence Platform (EDIP)

# Enterprise Canonical Data Model (ECDM)

| Property | Value |
|----------|-------|
| Document ID | DATA-001 |
| Version | 1.0 |
| Status | Approved |
| Phase | Phase 1.5 – Enterprise Data Architecture |
| Owner | Chief Architect |
| Last Updated | 2026-07-31 |

---

# Purpose

This document defines the Enterprise Canonical Data Model (ECDM) for EDIP.

The ECDM is the authoritative business representation of all enterprise entities managed by the platform.

It establishes:

- Common business vocabulary
- Data ownership
- Entity boundaries
- Cross-platform relationships
- Canonical identifiers

This model is technology independent.

---

# Design Principles

1. One Business Concept = One Canonical Entity

2. Every Entity Has One Owner

3. Every Entity Has One Identifier

4. Storage Technology Does Not Define the Model

5. APIs Expose Canonical Entities

6. Databases Implement the Canonical Model

---

# Enterprise Entity Map

```text
Enterprise Knowledge

├── Document Domain
│
├── Knowledge Domain
│
├── AI Domain
│
├── Agent Domain
│
├── Governance Domain
│
└── Administration Domain
```

---

# Domain 1 — Document

## Document

Description

A managed enterprise artifact.

Owner

Document Platform

Primary Identifier

DocumentID

Lifecycle

Created

↓

Uploaded

↓

Indexed

↓

Available

↓

Archived

↓

Deleted

Relationships

```
Document

├── Metadata

├── Version

├── Collection

├── Chunk
```

---

## Metadata

Represents descriptive attributes.

Examples

- Title
- Author
- Department
- Classification
- Language
- Tags

Owner

Document Platform

---

## Collection

Logical grouping of documents.

Examples

- HR Policies
- Legal Contracts
- Financial Reports

Owner

Document Platform

---

## Version

Immutable revision of a document.

Owner

Document Platform

---

# Domain 2 — Knowledge

## Chunk

Smallest searchable unit.

Owner

Retrieval Platform

Relationships

```
Chunk

↓

Embedding

↓

Citation
```

---

## Embedding

Vector representation.

Owner

Retrieval Platform

Storage

Qdrant

---

## Citation

Evidence supporting AI output.

Contains

- Document
- Page
- Bounding Box
- Confidence

Owner

Retrieval Platform

---

## Search Index

Logical search representation.

Owner

Retrieval Platform

---

# Domain 3 — Artificial Intelligence

## Conversation

Represents one user interaction.

Owner

AI Platform

---

## Message

Individual conversation message.

Types

- User
- Assistant
- System

Owner

AI Platform

---

## Response

Generated AI answer.

Owner

AI Platform

Contains

- Content
- Citations
- Model
- Tokens
- Cost

---

## Prompt Execution

Represents one model invocation.

Owner

AI Platform

---

# Domain 4 — Agent

## Workflow

Represents one execution graph.

Owner

Agent Platform

---

## Workflow Step

Single execution step.

Owner

Agent Platform

---

## Agent Session

Execution context.

Owner

Agent Platform

---

## Tool Invocation

Execution of one enterprise tool.

Owner

Agent Platform

---

# Domain 5 — Governance

## Prompt

Version-controlled prompt.

Owner

Governance Platform

---

## Model

Approved AI model.

Owner

Governance Platform

---

## Policy

Runtime governance rule.

Owner

Governance Platform

---

## Evaluation

Quality assessment.

Metrics

- Faithfulness
- Groundedness
- Precision
- Recall

Owner

Governance Platform

---

## Audit Record

Immutable history.

Owner

Governance Platform

---

# Domain 6 — Administration

## User

Platform user.

Owner

Administration

---

## Role

Security role.

Owner

Administration

---

## Permission

Permission assignment.

Owner

Administration

---

## Setting

Platform configuration.

Owner

Administration

---

# Canonical Relationships

```text
Collection
      │
      ▼
Document
      │
      ├─────────────► Metadata
      │
      ├─────────────► Version
      │
      └─────────────► Chunk
                        │
                        ▼
                  Embedding
                        │
                        ▼
                    Citation
                        │
                        ▼
                  Conversation
                        │
                        ▼
                     Response
                        │
                        ▼
                    Evaluation
                        │
                        ▼
                     Audit
```

---

# Ownership Matrix

| Entity | Platform | Storage |
|----------|----------|----------|
| Document | Document Platform | PostgreSQL + MinIO |
| Metadata | Document Platform | PostgreSQL |
| Collection | Document Platform | PostgreSQL |
| Version | Document Platform | PostgreSQL |
| Chunk | Retrieval Platform | PostgreSQL |
| Embedding | Retrieval Platform | Qdrant |
| Citation | Retrieval Platform | PostgreSQL |
| Search Index | Retrieval Platform | Qdrant |
| Conversation | AI Platform | PostgreSQL |
| Message | AI Platform | PostgreSQL |
| Response | AI Platform | PostgreSQL |
| Prompt Execution | AI Platform | PostgreSQL |
| Workflow | Agent Platform | PostgreSQL |
| Workflow Step | Agent Platform | PostgreSQL |
| Agent Session | Agent Platform | Redis |
| Tool Invocation | Agent Platform | PostgreSQL |
| Prompt | Governance Platform | PostgreSQL |
| Model | Governance Platform | PostgreSQL |
| Policy | Governance Platform | PostgreSQL |
| Evaluation | Governance Platform | PostgreSQL |
| Audit Record | Governance Platform | PostgreSQL |
| User | Administration | PostgreSQL |
| Role | Administration | PostgreSQL |
| Permission | Administration | PostgreSQL |
| Setting | Administration | PostgreSQL |

---

# Canonical Identifiers

Every entity uses a globally unique identifier (UUID).

Examples

| Entity | Identifier |
|----------|------------|
| Document | document_id |
| Chunk | chunk_id |
| Embedding | embedding_id |
| Conversation | conversation_id |
| Workflow | workflow_id |
| Prompt | prompt_id |
| Policy | policy_id |
| Evaluation | evaluation_id |

Identifiers are immutable and never reused.

---

# Architecture Rules

1. Every entity has exactly one owning platform.

2. Only the owning platform may modify the entity.

3. Cross-platform access occurs through APIs or events.

4. Canonical identifiers are immutable.

5. Storage technology must not leak into business terminology.

6. Every entity must be traceable to a business capability.

---

# Related Documents

- DDD-001 Domain Overview
- DDD-002 Bounded Contexts
- C4 Level 2 – Container Diagram
- C4 Level 3 Component Diagrams
- Requirements Traceability Matrix

---

# Exit Criteria

This document is complete when:

- Every canonical entity is defined.
- Ownership is assigned.
- Relationships are documented.
- Identifiers are standardized.
- Platform responsibilities are unambiguous.

---

# Next Deliverable

02_Entity_Relationship_Diagram.md