from dataclasses import dataclass


@dataclass(slots=True)
class IndexResult:
    """
    Result returned after a document has been indexed.
    """

    document_name: str
    pages: int
    chunks: int
    vectors: int
    duration_seconds: float
    success: bool