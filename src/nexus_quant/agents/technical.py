"""Technical baseline agent. Signals are evidence, not guaranteed forecasts."""

import pandas as pd

from nexus_quant.indicators import add_indicators
from nexus_quant.models import AgentEvidence, Direction


class TechnicalAgent:
    name = "technical"

    def analyze(self, candles: pd.DataFrame) -> AgentEvidence:
        features = add_indicators(candles).dropna()
        if len(features) < 2:
            return AgentEvidence(
                agent=self.name,
                direction=Direction.NEUTRAL,
                confidence=0.0,
                rationale="Insufficient history for indicator calculation.",
            )

        latest = features.iloc[-1]
        bullish = latest["ema_9"] > latest["ema_21"] and 50 <= latest["rsi_14"] <= 68
        bearish = latest["ema_9"] < latest["ema_21"] and latest["rsi_14"] < 45
        if bullish:
            direction, confidence = Direction.BULLISH, 0.60
            rationale = "EMA momentum is positive and RSI is within the baseline momentum band."
        elif bearish:
            direction, confidence = Direction.BEARISH, 0.60
            rationale = "EMA momentum is negative and RSI confirms weak momentum."
        else:
            direction, confidence = Direction.NEUTRAL, 0.35
            rationale = "The baseline technical conditions are mixed or inconclusive."

        return AgentEvidence(
            agent=self.name,
            direction=direction,
            confidence=confidence,
            rationale=rationale,
            features={
                "ema_9": float(latest["ema_9"]),
                "ema_21": float(latest["ema_21"]),
                "rsi_14": float(latest["rsi_14"]),
                "atr_14": float(latest["atr_14"]),
            },
        )
