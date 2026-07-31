# Enterprise Document Intelligence Platform (EDIP)

```text
┌──────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    Enterprise Users                                                  │
│                                                                                                      │
│  Business Analysts • Knowledge Workers • Engineers • Architects • Data Scientists • Developers      │
└──────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                │
                                                │ Natural Language Questions
                                                ▼
┌──────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                     Enterprise Document Intelligence Platform (EDIP)                                 │
│                                                                                                      │
│  • Document Ingestion                                                                               │
│  • Semantic Indexing                                                                                │
│  • Enterprise Retrieval                                                                             │
│  • Retrieval-Augmented Generation (RAG)                                                             │
│  • Source Attribution & Citations                                                                   │
│  • Evaluation & Quality Metrics                                                                     │
│  • Observability & Telemetry                                                                        │
└──────────────────────────────────────────────────────────────────────────────────────────────────────┘
        ▲                         ▲                          ▲                          ▲
        │                         │                          │                          │
        │                         │                          │                          │
┌──────────────────┐    ┌──────────────────────┐    ┌───────────────────┐    ┌────────────────────────┐
│ Enterprise        │    │ OpenAI Platform      │    │ Chroma Vector DB  │    │ LangSmith / MLflow     │
│ Documents         │    │ GPT-5 + Embeddings   │    │ Semantic Index    │    │ Evaluation & Tracing   │
│                   │    │                      │    │                   │    │                        │
│ • PDF             │    │ • GPT-5             │    │ • Embeddings      │    │ • Prompt Traces        │
│ • Word            │    │ • text-embedding-3  │    │ • Similarity      │    │ • Latency             │
│ • HTML            │    │                      │    │ • Retrieval       │    │ • Quality Metrics     │
│ • Text            │    │                      │    │                   │    │ • Cost Analytics      │
└──────────────────┘    └──────────────────────┘    └───────────────────┘    └────────────────────────┘
```