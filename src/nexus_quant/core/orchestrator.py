"""First-pass orchestrator: gathers verified evidence and delegates final decision."""
import pandas as pd
from nexus_quant.agents.economic import EconomicAgent
from nexus_quant.agents.sentiment import SentimentAgent
from nexus_quant.agents.technical import TechnicalAgent
from nexus_quant.core.decision import DecisionEngine
from nexus_quant.models import TradeDecision

class ResearchOrchestrator:
    def __init__(self, decision_engine: DecisionEngine | None = None):
        self.technical = TechnicalAgent()
        self.sentiment = SentimentAgent()
        self.economic = EconomicAgent()
        self.decision_engine = decision_engine or DecisionEngine()

    def evaluate(self, symbol: str, candles: pd.DataFrame,
                 macro_context: dict | None = None,
                 expected_gross_return: float = 0.0) -> TradeDecision:
        evidence = [
            self.technical.analyze(candles),
            self.sentiment.analyze(),
            self.economic.analyze(macro_context),
        ]
        return self.decision_engine.decide(symbol, evidence, expected_gross_return)
