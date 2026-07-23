# ADR-001 — Project Structure

## Status

Accepted

## Context

The Enterprise Document Intelligence Platform (EDIP) is intended to serve as a production-quality reference implementation of an enterprise Retrieval-Augmented Generation (RAG) platform.

The project requires:

- Clear separation of responsibilities
- Independent testing
- Replaceable components
- Long-term maintainability

## Decision

Adopt a feature-oriented modular architecture.

```
app/
    config/
    ingestion/
    retrieval/
    generation/
    evaluation/
    ui/
    utils/
```

## Consequences

### Positive

- Easier testing
- Better maintainability
- Supports dependency injection
- Supports future microservices

### Negative

- Slightly more initial complexity

## Alternatives Considered

- Flat project layout
- Monolithic notebook-based implementation
- Layered MVC architecture