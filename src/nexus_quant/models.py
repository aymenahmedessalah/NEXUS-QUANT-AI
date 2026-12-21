"""Typed domain models shared across NEXUS agents."""

from datetime import datetime, timezone
from enum import StrEnum

from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Direction(StrEnum):
    BULLISH = "bullish"
    BEARISH = "bearish"
    NEUTRAL = "neutral"


class Action(StrEnum):
    BUY = "buy"
    SELL = "sell"
    HOLD = "hold"


class Candle(BaseModel):
    symbol: str
    interval: str
    open_time: datetime
    close_time: datetime
    open: float = Field(gt=0)
    high: float = Field(gt=0)
    low: float = Field(gt=0)
    close: float = Field(gt=0)
    volume: float = Field(ge=0)


class AgentEvidence(BaseModel):
    agent: str
    direction: Direction
    confidence: float = Field(ge=0, le=1)
    rationale: str
    observed_at: datetime = Field(default_factory=utc_now)
    features: dict[str, float | str | bool] = Field(default_factory=dict)


class TradeDecision(BaseModel):
    symbol: str
    action: Action
    confidence: float = Field(ge=0, le=1)
    expected_gross_return: float = 0.0
    estimated_total_cost: float = 0.0
    expected_net_return: float = 0.0
    rationale: list[str] = Field(default_factory=list)
    evidence: list[AgentEvidence] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=utc_now)
