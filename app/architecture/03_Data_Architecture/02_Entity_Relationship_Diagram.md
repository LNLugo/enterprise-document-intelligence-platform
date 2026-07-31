# Enterprise Document Intelligence Platform (EDIP)

# Entity Relationship Diagram (ERD)

| Property | Value |
|----------|-------|
| Document ID | DATA-002 |
| Version | 1.0 |
| Status | Approved |
| Phase | Phase 1.5 – Enterprise Data Architecture |
| Owner | Chief Architect |
| Last Updated | 2026-07-31 |

---

# Purpose

This document defines the logical relationships between the canonical business entities in EDIP.

The ERD establishes:

- Entity ownership
- Cardinality
- Referential integrity
- Business relationships

This is a logical data model and is independent of any database technology.

---

# Design Principles

1. Every entity has one owner.
2. Every relationship has a business meaning.
3. Child entities cannot exist without their parent unless explicitly stated.
4. Foreign keys are implementation details and are not shown in this logical model.
5. Cross-domain relationships should be minimized.

---

# Enterprise Entity Relationship Diagram

```text
                               +----------------+
                               |   Collection   |
                               +-------+--------+
                                       |
                                  1..N |
                                       |
                                       ▼
                               +----------------+
                               |    Document    |
                               +-------+--------+
                                       |
            +--------------------------+---------------------------+
            |                          |                           |
          1 |                        1 |                         1 |
            ▼                          ▼                           ▼
     +-------------+           +---------------+          +---------------+
     |  Metadata   |           |    Version    |          |     Chunk     |
     +-------------+           +---------------+          +-------+-------+
                                                               |
                                                            1..N|
                                                               ▼
                                                       +---------------+
                                                       |  Embedding    |
                                                       +-------+-------+
                                                               |
                                                            1..N|
                                                               ▼
                                                       +---------------+
                                                       |   Citation    |
                                                       +-------+-------+
                                                               |
                                                               ▼
                                                       +---------------+
                                                       |   Response    |
                                                       +-------+-------+
                                                               |
                                                               ▼
                                                       +---------------+
                                                       | Conversation  |
                                                       +-------+-------+
                                                               |
                                                               ▼
                                                       +---------------+
                                                       | Workflow Step |
                                                       +-------+-------+
                                                               |
                                                               ▼
                                                       +---------------+
                                                       |   Workflow    |
                                                       +-------+-------+
                                                               |
                                                               ▼
                                                       +---------------+
                                                       | Evaluation    |
                                                       +-------+-------+
                                                               |
                                                               ▼
                                                       +---------------+
                                                       | Audit Record  |
                                                       +---------------+
```

---

# Core Relationships

## Collection → Document

Relationship

One Collection contains many Documents.

Cardinality

```
Collection (1)

↓

Documents (N)
```

---

## Document → Metadata

Relationship

One Document has exactly one Metadata record.

Cardinality

```
Document (1)

↓

Metadata (1)
```

---

## Document → Version

Relationship

One Document has many Versions.

Cardinality

```
Document (1)

↓

Version (N)
```

---

## Document → Chunk

Relationship

One Document is divided into many Chunks.

Cardinality

```
Document (1)

↓

Chunk (N)
```

---

## Chunk → Embedding

Relationship

One Chunk may have one or more Embeddings.

This supports future embedding model versioning.

Cardinality

```
Chunk (1)

↓

Embedding (N)
```

---

## Chunk → Citation

Relationship

One Chunk may appear in many Citations.

Cardinality

```
Chunk (1)

↓

Citation (N)
```

---

## Conversation → Response

Relationship

One Conversation contains many Responses.

Cardinality

```
Conversation (1)

↓

Response (N)
```

---

## Workflow → Workflow Step

Relationship

One Workflow contains many Workflow Steps.

Cardinality

```
Workflow (1)

↓

Workflow Step (N)
```

---

## Workflow → Evaluation

Relationship

Each completed workflow produces one or more Evaluations.

---

## Response → Evaluation

Relationship

Every AI response should have at least one Evaluation.

---

## Evaluation → Audit Record

Relationship

Every evaluation produces an immutable Audit Record.

---

# Entity Ownership

| Entity | Owner |
|----------|------|
| Collection | Document Platform |
| Document | Document Platform |
| Metadata | Document Platform |
| Version | Document Platform |
| Chunk | Retrieval Platform |
| Embedding | Retrieval Platform |
| Citation | Retrieval Platform |
| Conversation | AI Platform |
| Response | AI Platform |
| Workflow | Agent Platform |
| Workflow Step | Agent Platform |
| Evaluation | Governance Platform |
| Audit Record | Governance Platform |

---

# Canonical Base Entity

Every persistent entity inherits the following attributes:

| Attribute | Description |
|-----------|-------------|
| id | UUID |
| tenant_id | Multi-tenant identifier |
| created_at | Creation timestamp |
| created_by | User identifier |
| updated_at | Last update timestamp |
| updated_by | Last modifier |
| version | Optimistic concurrency version |
| status | Lifecycle status |
| correlation_id | End-to-end trace identifier |

---

# Lifecycle Relationships

```text
Collection
      │
      ▼
Document
      │
      ▼
Chunk
      │
      ▼
Embedding
      │
      ▼
Citation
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

# Business Rules

1. A Document must belong to exactly one Collection.

2. A Chunk cannot exist without a Document.

3. An Embedding cannot exist without a Chunk.

4. A Citation must reference a Chunk.

5. Every Response belongs to one Conversation.

6. Every Evaluation belongs to one Response.

7. Every Audit Record references one Evaluation.

---

# Architecture Constraints

- No entity may have multiple owners.
- Relationships are navigated through APIs, not direct database joins across bounded contexts.
- Child entities inherit tenant context from their parent.
- Soft deletion is preferred for business entities.
- Audit records are immutable.

---

# Related Documents

- DATA-001 Canonical Data Model
- DDD-002 Bounded Contexts
- C4 Level 3 Component Diagrams
- Requirements Traceability Matrix

---

# Exit Criteria

This document is complete when:

- All major business entities are related.
- Cardinality is defined.
- Ownership is defined.
- Lifecycle is represented.
- Base entity attributes are standardized.

---

# Next Deliverable

03_PostgreSQL_Schema.md