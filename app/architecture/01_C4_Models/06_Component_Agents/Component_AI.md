# Enterprise Document Intelligence Platform (EDIP)

# C4 Level 3 – Component Diagram

## AI Platform

| Property | Value |
|----------|-------|
| Document ID | C4-L3-AI-001 |
| Version | 1.0 |
| Status | Approved |
| Owner | Chief Architect |

---

# Purpose

The AI Platform provides a vendor-neutral abstraction for Large Language Models (LLMs) and Vision Language Models (VLMs).

Its responsibility is to transform retrieved enterprise knowledge into trustworthy, explainable AI responses.

The AI Platform never owns enterprise documents and never performs retrieval directly.

---

# Responsibilities

- Prompt Management
- Provider Routing
- Model Selection
- Structured Outputs
- Conversation Management
- Token Accounting
- Response Generation
- Response Streaming
- AI Telemetry

---

# Component Diagram

```text
                             AI Platform

                     +----------------------------+
                     |      API Controller        |
                     +-------------+--------------+
                                   |
                                   v
                     +----------------------------+
                     |       AI Service           |
                     +-------------+--------------+
                                   |
        +------------+-------------+-------------+-------------+
        |            |             |             |             |
        v            v             v             v             v
+---------------+ +---------------+ +---------------+ +---------------+ +---------------+
| Prompt        | | Provider      | | Conversation  | | Response      | | Telemetry     |
| Manager       | | Router        | | Manager       | | Builder       | | Service       |
+-------+-------+ +-------+-------+ +-------+-------+ +-------+-------+ +-------+-------+
        |                 |                 |                 |                 |
        +-----------------+-----------------+-----------------+-----------------+
                                  |
                                  v
                     +----------------------------+
                     |     Provider Adapter       |
                     +-------------+--------------+
                                   |
         +-----------+-------------+-------------+-------------+
         |           |                           |             |
         v           v                           v             v
     GPT-5      Azure OpenAI                 vLLM         Ollama
```

---

# Internal Components

## API Controller

Responsibilities

- REST APIs
- Authentication
- Authorization
- Request Validation

---

## AI Service

Responsibilities

- Execute AI workflow
- Coordinate providers
- Build prompts
- Manage execution

---

## Prompt Manager

Responsibilities

- Versioned prompts
- Prompt templates
- Prompt variables
- Prompt validation

---

## Provider Router

Responsibilities

- Provider selection
- Failover
- Load balancing
- Cost optimization

---

## Conversation Manager

Responsibilities

- Conversation state
- Memory
- Session tracking

---

## Response Builder

Responsibilities

- Structured outputs
- JSON validation
- Citation attachment
- Confidence scoring

---

## Telemetry Service

Responsibilities

- Token usage
- Cost tracking
- Latency
- Provider metrics

---

## Provider Adapter

Responsibilities

Provide a common interface for:

- GPT-5
- Azure OpenAI
- vLLM
- Ollama
- Future providers

No other platform may invoke providers directly.

---

# AI Execution Pipeline

```
Question

↓

Prompt Manager

↓

Provider Router

↓

Selected Model

↓

Raw Response

↓

Structured Output

↓

Citation Attachment

↓

Response
```

---

# Public APIs

POST /chat

POST /summarize

POST /extract

POST /compare

POST /classify

POST /translate

---

# Consumes

Retrieval Platform

- Evidence
- Citations
- Search Results

AI Governance

- Prompt Approval
- Policy Validation
- Model Approval

---

# Publishes

ResponseGenerated

ConversationStarted

ConversationCompleted

ProviderSelected

ModelExecuted

---

# Supported Providers

| Provider | Type |
|-----------|------|
| GPT-5 | LLM |
| Azure OpenAI | LLM |
| vLLM | Self-hosted |
| Ollama | Local |
| Future Providers | Pluggable |

---

# Architecture Rules

Rule 1

The AI Platform never performs retrieval.

Rule 2

The AI Platform never owns enterprise documents.

Rule 3

The AI Platform never bypasses Governance.

Rule 4

Every response must include citations when enterprise knowledge is used.

Rule 5

Every model invocation must be observable.

---

# Data Ownership

Conversation

Response

Prompt Execution

Provider Metrics

Token Usage

---

# Quality Attributes

Latency

<5 seconds

Availability

High

Scalability

Horizontal

Provider Independence

100%

Observability

Complete

---

# Traceability

FR-008

FR-009

FR-010

---

# Next Diagram

06_Component_Agents.md