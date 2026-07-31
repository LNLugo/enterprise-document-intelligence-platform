# Enterprise Document Intelligence Platform (EDIP)

# C4 Level 3 – Component Diagram

## Document Platform

| Property | Value |
|----------|-------|
| Document ID | C4-L3-DOC-001 |
| Version | 1.0 |
| Status | Approved |
| Phase | Phase 1 |
| Owner | Chief Architect |

---

# Purpose

The Document Platform is responsible for the complete lifecycle of enterprise
documents.

It is the authoritative owner of:

- Documents
- Metadata
- Versions
- Collections
- Classification
- Lifecycle

No other platform owns or modifies this data.

---

# Responsibilities

- Document Upload
- Metadata Management
- Version Management
- Classification
- Storage
- Document Retrieval
- Lifecycle Management
- Publishing Domain Events

---

# Component Diagram

```text
                             Document Platform

                         +---------------------------+
                         |     API Controller        |
                         +-------------+-------------+
                                       |
                                       v
                         +---------------------------+
                         |     Document Service      |
                         +-------------+-------------+
                                       |
         +-----------------------------+-----------------------------+
         |              |              |             |               |
         v              v              v             v               v
+----------------+ +-------------+ +------------+ +-----------+ +---------------+
| Upload Service | | Metadata    | | Version    | | Storage   | | Classification|
|                | | Service     | | Service    | | Service   | | Service       |
+--------+-------+ +------+------+ +------+-----+ +------+----+ +-------+-------+
         |                |                |              |              |
         +----------------+----------------+--------------+--------------+
                                          |
                                          v
                              +-------------------------+
                              | Document Repository     |
                              +------------+------------+
                                           |
                        +------------------+-------------------+
                        |                                      |
                        v                                      v
                PostgreSQL                              MinIO Object Storage
```

---

# Internal Components

## API Controller

Responsibilities

- REST endpoints
- Request validation
- Authentication
- Authorization
- Response formatting

Does Not Contain

Business logic

---

## Document Service

Responsibilities

- Orchestration
- Business rules
- Transactions
- Domain events

---

## Upload Service

Responsibilities

- Upload validation
- Virus scan integration
- File checksum
- Duplicate detection

---

## Metadata Service

Responsibilities

- Metadata extraction
- Metadata validation
- Metadata updates

---

## Version Service

Responsibilities

- Version numbering
- Immutable history
- Rollback support

---

## Storage Service

Responsibilities

- Store original document
- Retrieve document
- Delete document
- Archive document

Storage Target

MinIO

---

## Classification Service

Responsibilities

- Document type
- Business classification
- Sensitivity
- Retention category

---

## Document Repository

Responsibilities

Persistence abstraction

Never exposes SQL.

---

# External Dependencies

Consumes

- Identity Provider
- API Gateway

Publishes

```
DocumentUploaded

DocumentUpdated

DocumentDeleted

MetadataUpdated

DocumentClassified
```

---

# REST APIs

## Upload Document

```
POST /documents
```

---

## Get Document

```
GET /documents/{id}
```

---

## Update Metadata

```
PUT /documents/{id}/metadata
```

---

## Delete Document

```
DELETE /documents/{id}
```

---

## Get Versions

```
GET /documents/{id}/versions
```

---

## Create Collection

```
POST /collections
```

---

# Domain Events

| Event | Published By |
|---------|--------------|
| DocumentUploaded | Upload Service |
| MetadataUpdated | Metadata Service |
| VersionCreated | Version Service |
| DocumentDeleted | Storage Service |
| DocumentClassified | Classification Service |

---

# Data Ownership

| Entity | Owner |
|----------|------|
| Document | Document Platform |
| Metadata | Document Platform |
| Collection | Document Platform |
| Version | Document Platform |

---

# Security

Authentication

Enterprise Identity

Authorization

RBAC

ABAC

Encryption

TLS

Storage Encryption

Audit

Every operation is audited.

---

# Quality Attributes

Availability

High

Scalability

Horizontal

Performance

Optimized for concurrent uploads

Reliability

Transactional

Maintainability

High

Observability

OpenTelemetry

---

# Traceability

| Requirement | Component |
|-------------|-----------|
| FR-001 | Upload Service |
| FR-002 | Metadata Service |
| FR-003 | Version Service |
| FR-004 | Storage Service |
| FR-005 | Classification Service |

---

# Related Documents

- C4 Level 2 Container Diagram
- DDD Domain Overview
- Bounded Contexts
- Context Map
- ADR Catalog

---

# Exit Criteria

This component diagram is complete when:

- Responsibilities are clearly defined.
- APIs are identified.
- Events are identified.
- Data ownership is defined.
- Security requirements are documented.
- Traceability to FRs is complete.

---

# Next Component Diagram

04_Component_Retrieval.md
