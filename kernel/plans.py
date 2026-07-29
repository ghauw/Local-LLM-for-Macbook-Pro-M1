from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class ExecutionPlan:
    capability: str
    model: str
    max_tokens: int
    keep_alive: str
    latency_target_s: Optional[float]
    quality: str
    reason: str
