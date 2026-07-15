from dataclasses import dataclass, field
from typing import Any


@dataclass
class SharedContext:
    user_query: str = ""

    ward_name: str = ""

    retrieved_data: Any = None

    analytics: list[str] = field(default_factory=list)

    predictions: list[str] = field(default_factory=list)

    mapping: list[str] = field(default_factory=list)

    recommendations: list[str] = field(default_factory=list)

    confidence: str = ""

    source: str = ""

    metadata: dict = field(default_factory=dict)