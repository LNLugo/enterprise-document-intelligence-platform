 # Enterprise Document Intelligence Platform (EDIP)

# Runtime Architecture

## Enterprise RAG Query Workflow

| Property | Value |
|----------|-------|
| Document ID | RT-002 |
| Version | 1.0 |
| Status | Approved |
| Phase | Phase 1 |
| Owner | Chief Architect |
| Last Updated | 2026-07-31 |

---

# Purpose

This document describes the runtime execution flow for a Retrieval-Augmented Generation (RAG) query.

The objective is to demonstrate how EDIP transforms a user's natural language question into a grounded, evidence-based response using enterprise documents.

---

# Business Scenario

A user asks:

> "Summarize the cybersecurity requirements in our Vendor Security Policy."

EDIP shall:

- Authenticate the user
- Validate permissions
- Retrieve relevant knowledge
- Generate an AI response
- Attach supporting citations
- Evaluate the response
- Audit the interaction
- Return the answer

---

# End-to-End Runtime Flow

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
Authentication & Authorization
      │
      ▼
Agent Platform
      │
      ▼
Planner Agent
      │
      ▼
Retrieval Agent
      │
      ▼
Retrieval Platform
      │
      ├── Hybrid Search (BM25)
      ├── Vector Search (Qdrant)
      ├── Late Interaction Retrieval
      ├── Cross-Encoder Reranking
      └── Citation Builder
      │
      ▼
Evidence Package
      │
      ▼
AI Platform
      │
      ├── Prompt Manager
      ├── Provider Router
      ├── Model Execution
      └── Response Builder
      │
      ▼
Draft Response
      │
      ▼
Governance Platform
      │
      ├── Policy Validation
      ├── AI Evaluation
      ├── Audit Logging
      └── Risk Assessment
      │
      ▼
Approved Response
      │
      ▼
Enterprise AI Gateway
      │
      ▼
Web Portal
      │
      ▼
Business User
```

---

# Detailed Runtime Steps

## Step 1 — User Submission

```
POST /chat
```

Input

- Question
- Conversation ID
- User Context

---

## Step 2 — Enterprise AI Gateway

Performs:

- Authentication
- Authorization
- Rate Limiting
- Correlation ID
- Trace ID

---

## Step 3 — Planner Agent

Determines:

- User intent
- Required tools
- Retrieval strategy
- AI workflow

Output

Execution Plan

---

## Step 4 — Retrieval Agent

Invokes

```
POST /retrieve
```

---

## Step 5 — Retrieval Platform

Pipeline

```
Query

↓

Query Expansion

↓

Hybrid Search

↓

Vector Search

↓

Late Interaction Retrieval

↓

Cross Encoder Reranking

↓

Top K Results

↓

Citation Builder
```

Output

Evidence Package

Contains

- Ranked Chunks
- Metadata
- Confidence Scores
- Citations

---

## Step 6 — AI Platform

Prompt Builder combines:

- User Question
- Retrieved Evidence
- Prompt Template
- Conversation Context
- Governance Constraints

Provider Router selects the approved model.

Supported Providers

- GPT-5
- Azure OpenAI
- vLLM
- Ollama

Output

Draft Response

---

## Step 7 — Governance Platform

Performs

### Policy Validation

Examples

- Approved model
- Data classification
- Token limits
- Cost limits

---

### AI Evaluation

Measures

- Faithfulness
- Context Precision
- Context Recall
- Groundedness
- Citation Coverage
- Hallucination Risk

---

### Audit Logging

Stores

- User
- Prompt Version
- Model
- Cost
- Evaluation Scores
- Timestamp

---

## Step 8 — Response Returned

The response includes

- Answer
- Supporting Citations
- Confidence
- Evaluation Summary
- Response Metadata

---

# Evidence Package

```text
Evidence Package

Question

Retrieved Chunks

Rank Score

Document IDs

Page Numbers

Bounding Boxes

Citations

Retrieval Confidence
```

The AI Platform reasons only over the Evidence Package.

It never performs document retrieval directly.

---

# Runtime Events

| Event | Publisher | Consumer |
|--------|-----------|----------|
| ConversationStarted | AI Platform | Governance Platform |
| RetrievalCompleted | Retrieval Platform | AI Platform |
| ResponseGenerated | AI Platform | Governance Platform |
| EvaluationCompleted | Governance Platform | Observability Platform |
| AuditRecorded | Governance Platform | Observability Platform |

---

# Failure Scenarios

## No Results Found

Return

```
No relevant enterprise knowledge found.
```

No hallucinated response is permitted.

---

## Model Failure

Provider Router attempts failover.

Order

1. Primary Provider
2. Secondary Provider
3. Self-hosted Model

---

## Policy Violation

Execution stops.

Response

```
Request denied by governance policy.
```

---

## Low Groundedness

Governance Platform flags the response.

Options

- Return warning
- Request human review
- Reject response

---

# Observability

Every query emits:

- Correlation ID
- Trace ID
- Workflow ID
- Retrieval Latency
- Model Latency
- End-to-End Response Time
- Prompt Version
- Model Name
- Token Usage
- Cost
- Evaluation Scores
- Citation Count

---

# Security

- TLS Encryption
- RBAC
- ABAC
- Prompt Validation
- Policy Enforcement
- Immutable Audit Trail

---

# Success Criteria

A successful RAG query:

- Authenticates the user
- Retrieves relevant evidence
- Generates a grounded response
- Includes citations
- Passes governance validation
- Is evaluated
- Is audited
- Is fully observable

---

# Related Documents

- C4-L3-RET-001 — Retrieval Platform
- C4-L3-AI-001 — AI Platform
- C4-L3-AGT-001 — Agent Platform
- C4-L3-GOV-001 — Governance Platform
- OPS-OBS-001 — Observability Architecture

---

# Exit Criteria

This document is complete when:

- End-to-end runtime is documented.
- Retrieval and generation responsibilities are separated.
- Governance checkpoints are defined.
- Failure scenarios are documented.
- Observability requirements are specified.

---

# Next Runtime

03_Agent_Workflow.md