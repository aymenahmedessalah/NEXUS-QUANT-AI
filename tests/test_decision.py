from nexus_quant.core.decision import DecisionEngine
from nexus_quant.models import Action, AgentEvidence, Direction

def test_no_evidence_means_hold():
    assert DecisionEngine().decide("BTCUSDT", []).action == Action.HOLD

def test_zero_confidence_sentiment_does_not_create_trade():
    evidence = [AgentEvidence(agent="sentiment", direction=Direction.BULLISH,
                              confidence=0, rationale="No feed configured")]
    assert DecisionEngine().decide("BTCUSDT", evidence, 0.01).action == Action.HOLD
