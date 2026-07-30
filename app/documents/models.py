from dataclasses import dataclass


@dataclass
class DocumentInfo:
    name: str
    pages: int
    chunks: int
    indexed: bool