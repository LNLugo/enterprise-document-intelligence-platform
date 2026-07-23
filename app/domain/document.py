from dataclasses import dataclass
from typing import Any

@dataclass(slots=True)
class EDIPDocument:
    """Internal representation of a document."""

    content: str
    metadata: dict[str, Any]