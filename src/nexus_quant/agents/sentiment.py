"""Sentiment agent interface.

A neutral result is returned until a timestamped, licensed, quality-controlled
sentiment data source is configured. No synthetic sentiment is generated.
"""

from nexus_quant.models import AgentEvidence, Direction


class SentimentAgent:
    name = "sentiment"

    def analyze(self) -> AgentEvidence:
        return AgentEvidence(
            agent=self.name,
            direction=Direction.NEUTRAL,
            confidence=0.0,
            rationale="No verified sentiment feed is configured; sentiment is excluded.",
        )
