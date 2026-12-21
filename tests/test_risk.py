from nexus_quant.models import Action, TradeDecision
from nexus_quant.risk.manager import RiskManager

def test_daily_loss_limit_blocks_entry():
    decision = TradeDecision(symbol="BTCUSDT", action=Action.BUY, confidence=0.9,
                             expected_gross_return=0.01, expected_net_return=0.005)
    result = RiskManager().evaluate(decision, balance=25, daily_realized_pnl=-0.60,
                                    stop_distance_rate=0.005)
    assert not result.approved
