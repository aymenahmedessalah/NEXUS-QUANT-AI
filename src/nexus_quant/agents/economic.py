"""Macro context adapter contract with neutral fallback until verified data is wired."""
from nexus_quant.models import AgentEvidence, Direction

class EconomicAgent:
    name = "economic"

    def analyze(self, context: dict | None = None) -> AgentEvidence:
        if not context:
            return AgentEvidence(agent=self.name, direction=Direction.NEUTRAL, confidence=0.0,
                                 rationale="No timestamped macroeconomic context is configured.")
        # Context must be normalized by a trusted source adapter before reaching this agent.
        required = {"risk_regime", "observed_at", "source"}
        if not required.issubset(context):
            return AgentEvidence(agent=self.name, direction=Direction.NEUTRAL, confidence=0.0,
                                 rationale="Macro context is incomplete; excluded from decision.")
        regime = str(context["risk_regime"]).lower()
        if regime == "risk_on":
            return AgentEvidence(agent=self.name, direction=Direction.BULLISH, confidence=0.45,
                                 rationale=f"Verified macro context indicates risk-on ({context['source']}).")
        if regime == "risk_off":
            return AgentEvidence(agent=self.name, direction=Direction.BEARISH, confidence=0.45,
                                 rationale=f"Verified macro context indicates risk-off ({context['source']}).")
        return AgentEvidence(agent=self.name, direction=Direction.NEUTRAL, confidence=0.2,
                             rationale="Macro context is neutral or not classified.")
