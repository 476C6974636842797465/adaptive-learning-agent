"""Bayesian Knowledge Tracing (BKT) for mastery estimation."""
import numpy as np
from dataclasses import dataclass, field

@dataclass
class BKTParams:
    p_init: float = 0.3      # P(L0) — initial knowledge
    p_transit: float = 0.1    # P(T) — learning rate
    p_slip: float = 0.1       # P(S) — slip probability
    p_guess: float = 0.25     # P(G) — guess probability

@dataclass
class KnowledgeTracer:
    params: BKTParams = field(default_factory=BKTParams)

    def update(self, p_known: float, is_correct: bool) -> float:
        """Update mastery estimate given an observation."""
        p = self.params
        if is_correct:
            posterior = (p_known * (1 - p.p_slip)) / (
                p_known * (1 - p.p_slip) + (1 - p_known) * p.p_guess
            )
        else:
            posterior = (p_known * p.p_slip) / (
                p_known * p.p_slip + (1 - p_known) * (1 - p.p_guess)
            )
        # Apply learning transition
        updated = posterior + (1 - posterior) * p.p_transit
        return float(np.clip(updated, 0.0, 1.0))

    def estimate_mastery(self, responses: list[bool]) -> float:
        """Estimate mastery from a sequence of responses."""
        p = self.params.p_init
        for correct in responses:
            p = self.update(p, correct)
        return p
