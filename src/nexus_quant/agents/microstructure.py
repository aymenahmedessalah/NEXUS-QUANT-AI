"""Order-book imbalance analysis; requires a fresh public depth snapshot."""
from datetime import datetime, timezone
from nexus_quant.models import AgentEvidence, Direction

class MicrostructureAgent:
    name = "microstructure"

    def analyze(self, bids: list[list[str]], asks: list[list[str]],
                observed_at: datetime | None = None, max_age_seconds: int = 5) -> AgentEvidence:
        observed_at = observed_at or datetime.now(timezone.utc)
        now = datetime.now(timezone.utc)
        age = (now - observed_at).total_seconds()
        if age < 0 or age > max_age_seconds or not bids or not asks:
            return AgentEvidence(agent=self.name, direction=Direction.NEUTRAL, confidence=0.0,
                                 rationale="Order-book snapshot is missing, stale, or invalid.")
        bid_depth = sum(float(level[0]) * float(level[1]) for level in bids[:10])
        ask_depth = sum(float(level[0]) * float(level[1]) for level in asks[:10])
        total = bid_depth + ask_depth
        if total <= 0:
            return AgentEvidence(agent=self.name, direction=Direction.NEUTRAL, confidence=0.0,
                                 rationale="Order-book depth is empty.")
        imbalance = (bid_depth - ask_depth) / total
        if imbalance >= 0.20:
            direction, confidence = Direction.BULLISH, min(0.65, 0.4 + abs(imbalance) / 2)
        elif imbalance <= -0.20:
            direction, confidence = Direction.BEARISH, min(0.65, 0.4 + abs(imbalance) / 2)
        else:
            direction, confidence = Direction.NEUTRAL, 0.25
        return AgentEvidence(agent=self.name, direction=direction, confidence=confidence,
                             rationale="Top-10-level quote-notional depth imbalance.",
                             features={"bid_quote_depth": bid_depth, "ask_quote_depth": ask_depth,
                                       "imbalance": imbalance, "age_seconds": age})
