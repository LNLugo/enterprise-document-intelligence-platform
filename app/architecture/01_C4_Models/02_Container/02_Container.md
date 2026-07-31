# EDIP Enterprise Document Intelligence Platform
# C4 Level 2 – Container Diagram

**Project:** Enterprise Document Intelligence Platform (EDIP)

**Document ID:** C4-L2-Container

**Version:** 1.0

**Status:** Approved

**Owner:** Chief Architect

**Last Updated:** July 2026

---

# Purpose

This document defines the **Level 2 (Container)** architecture for the Enterprise Document Intelligence Platform (EDIP).

The objective of this view is to describe the major deployable applications (containers), their responsibilities, ownership boundaries, and interactions.

This document serves as the architectural contract between Enterprise Architecture and Engineering.

---

# Scope

Included

- User-facing applications
- Backend platforms
- AI platforms
- Data stores
- Infrastructure services
- Model serving

Excluded

- Internal component design
- Class diagrams
- Sequence diagrams
- Infrastructure topology

These are covered in later C4 levels.

---

# Architecture Principles

The container architecture follows these principles:

- API First
- Cloud Agnostic
- AI Governance by Design
- Zero Trust Security
- Domain Driven Design
- Provider Abstraction
- Stateless Services
- Loose Coupling
- Infrastructure as Code

---

# C4 Level 2 Container Diagram

```text
                                    ┌─────────────────────────────────────────────┐
                                    │              Enterprise Users               │
                                    │─────────────────────────────────────────────│
                                    │ Business Users • Legal • Finance • Admin    │
                                    └──────────────────────┬──────────────────────┘
                                                           │
                                             HTTPS / OIDC / OAuth2
                                                           │
                ┌──────────────────────────────────────────┴──────────────────────────────────────────┐
                │                                                                                     │
        ┌───────▼────────┐                                                               ┌────────────▼─────────┐
        │   Web Portal   │                                                               │    Admin Portal      │
        │ React / NextJS │                                                               │ React / NextJS       │
        └───────┬────────┘                                                               └────────────┬─────────┘
                │                                                                                     │
                └──────────────────────────────────────┬──────────────────────────────────────────────┘
                                                       │
                                            API Gateway / BFF
                                    Authentication • Authorization
                                    Routing • Rate Limiting • Audit
                                                       │
 ──────────────────────────────────────────────────────┼──────────────────────────────────────────────────────
                                                       │
        ┌──────────────────────┬────────────────────────┼────────────────────────┬──────────────────────┐
        │                      │                        │                        │                      │
        ▼                      ▼                        ▼                        ▼                      ▼
┌────────────────┐   ┌────────────────┐      ┌────────────────┐      ┌────────────────┐     ┌────────────────┐
│ Document       │   │ Retrieval      │      │ Governance     │      │ Agent          │     │ AI Platform    │
│ Platform       │   │ Platform       │      │ Platform       │      │ Platform       │     │ Provider Layer │
├────────────────┤   ├────────────────┤      ├────────────────┤      ├────────────────┤     ├────────────────┤
│ Upload         │   │ Hybrid Search  │      │ AI Inventory   │      │ Supervisor     │     │ Prompt Mgmt    │
│ Metadata       │   │ BM25           │      │ Model Registry │      │ Planner        │     │ Provider Router│
│ Versioning     │   │ Vector Search  │      │ Prompt Registry│      │ Retriever      │     │ GPT-5          │
│ Classification │   │ ColQwen2       │      │ Policy Engine  │      │ Citation       │     │ Azure OpenAI   │
│ Lifecycle      │   │ Reranker       │      │ Risk Engine    │      │ Evaluation     │     │ vLLM           │
│ Storage        │   │ Citations      │      │ Audit          │      │ Governance     │     │ Ollama         │
└──────┬─────────┘   └──────┬─────────┘      └──────┬─────────┘      └──────┬─────────┘     └────────┬───────┘
       │                    │                        │                        │                        │
       └────────────────────┴────────────────────────┴────────────────────────┴────────────────────────┘
                                                       │
───────────────────────────────────────────────────────┼──────────────────────────────────────────────────────
                                                       │
                          ┌──────────────┬─────────────┼──────────────┬──────────────┐
                          │              │             │              │              │
                          ▼              ▼             ▼              ▼              ▼
                  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌──────────────┐
                  │PostgreSQL  │ │ Qdrant     │ │ Redis      │ │ MinIO      │ │ Event Bus    │
                  ├────────────┤ ├────────────┤ ├────────────┤ ├────────────┤ ├──────────────┤
                  │Metadata    │ │Embeddings  │ │Cache       │ │Documents   │ │Future Kafka/ │
                  │Audit       │ │Collections │ │Sessions    │ │Images      │ │RabbitMQ/SB   │
                  │Users       │ │Hybrid IDX  │ │Agent State │ │Artifacts   │ │              │
                  │Configs     │ │            │ │            │ │            │ │              │
                  └─────┬──────┘ └─────┬──────┘ └─────┬──────┘ └─────┬──────┘ └──────────────┘
                        │              │              │              │
                        └──────────────┴──────────────┴──────────────┘
                                                       │
                                             Model Serving Layer
                                    ┌────────────────────────────────┐
                                    │ vLLM                           │
                                    │ OpenAI                         │
                                    │ Azure OpenAI                   │
                                    │ Ollama                         │
                                    │ Future Providers               │
                                    └────────────────────────────────┘

══════════════════════════════════════════════════════════════════════════════════════════════

Cross-Cutting Enterprise Services

• Microsoft Entra ID / Okta
• OpenTelemetry
• Prometheus
• Grafana
• Langfuse
• Arize Phoenix
• Azure Key Vault / AWS Secrets Manager
• TLS Encryption
• RBAC / ABAC
• AI Evaluation
• Audit Logging
• Cost Monitoring
• Health Checks
```

---

# Container Catalog

| Container | Purpose | Technology |
|------------|----------|------------|
| Web Portal | End-user experience | React / Next.js |
| Admin Portal | Platform administration | React / Next.js |
| API Gateway | Routing, Authentication, Authorization | FastAPI |
| Document Platform | Document lifecycle | Python / FastAPI |
| Retrieval Platform | Hybrid and multimodal search | Python |
| AI Platform | Model provider abstraction | Python |
| Agent Platform | LangGraph orchestration | LangGraph |
| Governance Platform | AI Governance | Python |
| PostgreSQL | Operational data | PostgreSQL |
| Qdrant | Vector database | Qdrant |
| Redis | Cache & Agent State | Redis |
| MinIO | Object storage | MinIO |
| Event Bus | Asynchronous messaging | Kafka / RabbitMQ / Azure Service Bus |
| Model Serving | LLM/VLM inference | vLLM / OpenAI / Azure OpenAI / Ollama |

---

# Container Responsibilities

## Web Portal

Responsible for:

- Authentication
- Search
- Chat
- Document Upload
- Document Viewer

---

## API Gateway

Responsible for:

- Authentication
- Authorization
- Routing
- Rate Limiting
- API Versioning
- Audit Logging

---

## Document Platform

Owns:

- Documents
- Metadata
- Versioning
- Classification
- Storage Lifecycle

---

## Retrieval Platform

Owns:

- Hybrid Search
- Vector Search
- Reranking
- Citation Retrieval

---

## Agent Platform

Owns:

- Supervisor Agent
- Planner Agent
- Retrieval Agent
- Citation Agent
- Evaluation Agent
- Governance Agent

---

## AI Platform

Owns:

- Prompt Management
- Provider Routing
- Model Invocation
- Structured Outputs
- Token Accounting

---

## Governance Platform

Owns:

- AI Inventory
- Prompt Registry
- Model Registry
- Policy Engine
- Risk Assessment
- Audit

---

# Data Ownership

| Data | Owner |
|------|-------|
| Documents | Document Platform |
| Metadata | Document Platform |
| Embeddings | Retrieval Platform |
| Prompt Registry | Governance Platform |
| Model Registry | Governance Platform |
| Conversations | AI Platform |
| Audit Logs | Governance Platform |

---

# Communication Rules

1. Containers communicate only through APIs or Events.

2. No container may directly modify another container's database.

3. The AI Platform is the only container permitted to communicate with AI providers.

4. All AI interactions must be audited.

5. All user requests must pass through the API Gateway.

---

# Architecture Decision Records

| ADR | Decision |
|------|----------|
| ADR-002 | Qdrant selected as vector database |
| ADR-003 | Docling selected for document parsing |
| ADR-004 | LangGraph selected for agent orchestration |
| ADR-005 | Provider abstraction for AI models |
| ADR-006 | EDIP implemented as a modular platform |

---

# Traceability

| Container | Functional Requirements |
|-----------|-------------------------|
| Document Platform | FR-001 – FR-005 |
| Retrieval Platform | FR-006 – FR-009 |
| AI Platform | FR-008 – FR-010 |
| Agent Platform | FR-008 – FR-011 |
| Governance Platform | FR-011 – FR-014 |

---

# Architecture Review Status

| Review Area | Status |
|--------------|--------|
| Business Alignment | Approved |
| Security | Approved |
| AI Governance | Approved |
| Cloud Strategy | Approved |
| Enterprise Architecture | Approved |

---

# Next Deliverable

**C4 Level 3 – Component Diagrams**

- Document Platform
- Retrieval Platform
- AI Platform
- Agent Platform
- Governance Platform
- API Gateway

These diagrams will decompose each container into its internal components.