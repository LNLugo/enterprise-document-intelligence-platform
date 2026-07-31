Context

The ingestion process performs multiple distinct responsibilities.

Decision

Implement ingestion as a sequence of focused services, each responsible for one stage of processing.

Consequences

Positive:

Easier testing
Easier maintenance
Replaceable implementations
Better observability
Simpler debugging

Trade-offs:

More classes and files
Slightly higher initial complexity

This is exactly the kind of trade-off architects document.