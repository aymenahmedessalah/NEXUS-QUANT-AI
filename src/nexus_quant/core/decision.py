"""Conservative decision aggregation; no forced trades."""
from nexus_quant.models import Action, AgentEvidence, Direction, TradeDecision

class DecisionEngine:
    def __init__(self, minimum_confidence: float = 0.65, estimated_round_trip_cost: float = 0.003):
        self.minimum_confidence = minimum_confidence
        self.estimated_round_trip_cost = estimated_round_trip_cost

    def decide(self, symbol: str, evidence: list[AgentEvidence],
               expected_gross_return: float = 0.0) -> TradeDecision:
        usable = [item for item in evidence if item.confidence > 0]
        if not usable:
            return TradeDecision(symbol=symbol, action=Action.HOLD, confidence=0,
                                 rationale=["No verified evidence is available."], evidence=evidence)
        total = sum(item.confidence for item in usable)
        bullish = sum(item.confidence for item in usable if item.direction == Direction.BULLISH)
        bearish = sum(item.confidence for item in usable if item.direction == Direction.BEARISH)
        confidence = max(bullish, bearish) / total
        expected_net = expected_gross_return - self.estimated_round_trip_cost
        action = Action.HOLD
        rationale = ["Evidence is mixed or the estimated net edge is insufficient."]
        if bullish > bearish and confidence >= self.minimum_confidence and expected_net > 0:
            action = Action.BUY
            rationale = ["Bullish evidence passed the confidence threshold.",
                         "Estimated edge is positive after estimated costs."]
        elif bearish > bullish and confidence >= self.minimum_confidence:
            rationale = ["Bearish evidence dominates; no new spot position is opened."]
        return TradeDecision(symbol=symbol, action=action, confidence=confidence,
                             expected_gross_return=expected_gross_return,
                             estimated_total_cost=self.estimated_round_trip_cost,
                             expected_net_return=expected_net, rationale=rationale, evidence=evidence)
