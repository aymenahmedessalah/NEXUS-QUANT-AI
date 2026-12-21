"""Risk checks independent from strategy and signal generation."""
from dataclasses import dataclass
from nexus_quant.config import settings
from nexus_quant.models import Action, TradeDecision

@dataclass(frozen=True)
class RiskResult:
    approved: bool
    reason: str
    max_position_quote: float

class RiskManager:
    def __init__(self, max_daily_loss_rate=None, max_risk_per_trade_rate=None,
                 taker_fee_rate=None, slippage_rate=None):
        self.max_daily_loss_rate = settings.max_daily_loss_rate if max_daily_loss_rate is None else max_daily_loss_rate
        self.max_risk_per_trade_rate = settings.max_risk_per_trade_rate if max_risk_per_trade_rate is None else max_risk_per_trade_rate
        self.taker_fee_rate = settings.taker_fee_rate if taker_fee_rate is None else taker_fee_rate
        self.slippage_rate = settings.estimated_slippage_rate if slippage_rate is None else slippage_rate

    def evaluate(self, decision: TradeDecision, balance: float, daily_realized_pnl: float,
                 stop_distance_rate: float) -> RiskResult:
        if decision.action != Action.BUY:
            return RiskResult(False, "Only BUY entries are evaluated by this spot-entry gate.", 0.0)
        if balance <= 0:
            return RiskResult(False, "Balance must be positive.", 0.0)
        if daily_realized_pnl <= -(balance * self.max_daily_loss_rate):
            return RiskResult(False, "Daily loss limit reached; stop trading.", 0.0)
        if stop_distance_rate <= 0 or stop_distance_rate >= 0.10:
            return RiskResult(False, "Stop distance is missing or outside the allowed range.", 0.0)
        risk_budget = balance * self.max_risk_per_trade_rate
        position_by_stop = risk_budget / stop_distance_rate
        estimated_round_trip_cost = 2 * (self.taker_fee_rate + self.slippage_rate)
        if decision.expected_net_return <= 0:
            return RiskResult(False, "Expected net return is not positive after estimated costs.", 0.0)
        if decision.expected_gross_return <= estimated_round_trip_cost:
            return RiskResult(False, "Gross edge does not cover estimated round-trip costs.", 0.0)
        max_position = min(position_by_stop, balance * 0.95)
        if max_position <= 0:
            return RiskResult(False, "Calculated position size is zero.", 0.0)
        return RiskResult(True, "Risk checks passed; paper-trading approval only.", max_position)
