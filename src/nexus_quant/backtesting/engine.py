"""Transparent long-only baseline; signal at close, fill at next candle open."""
import pandas as pd
from nexus_quant.indicators import add_indicators

def run_momentum_backtest(candles: pd.DataFrame, fee_rate: float = 0.001,
                          slippage_rate: float = 0.0005, take_profit_rate: float = 0.007,
                          stop_loss_rate: float = 0.005) -> dict:
    if len(candles) < 30:
        raise ValueError("At least 30 candles are required.")
    frame = add_indicators(candles).reset_index(drop=True)
    cash, entry = 1.0, None
    returns, equity, total_cost = [], [1.0], 0.0
    for i in range(22, len(frame) - 1):
        row, nxt = frame.iloc[i], frame.iloc[i + 1]
        if pd.isna(row["rsi_14"]) or pd.isna(row["volume_sma_20"]):
            equity.append(cash)
            continue
        if entry is None:
            if row["ema_9"] > row["ema_21"] and 50 <= row["rsi_14"] <= 68 and row["volume"] >= row["volume_sma_20"]:
                entry = float(nxt["open"]) * (1 + slippage_rate)
        else:
            mark = float(nxt["open"])
            raw_return = mark / entry - 1
            if raw_return >= take_profit_rate or raw_return <= -stop_loss_rate or row["ema_9"] < row["ema_21"]:
                exit_fill = mark * (1 - slippage_rate)
                gross = exit_fill / entry - 1
                net = (1 + gross) * (1 - fee_rate) ** 2 - 1
                returns.append(net)
                total_cost += 2 * fee_rate
                cash *= 1 + net
                entry = None
        equity.append(cash)
    if entry is not None:
        gross = (float(frame.iloc[-1]["close"]) * (1 - slippage_rate)) / entry - 1
        net = (1 + gross) * (1 - fee_rate) ** 2 - 1
        returns.append(net)
        cash *= 1 + net
        equity.append(cash)
    wins = sum(x > 0 for x in returns)
    gains = sum(x for x in returns if x > 0)
    losses = abs(sum(x for x in returns if x < 0))
    peak, drawdowns = equity[0], []
    for value in equity:
        peak = max(peak, value)
        drawdowns.append((peak - value) / peak)
    return {
        "trades": len(returns), "wins": wins, "losses": len(returns) - wins,
        "win_rate": wins / len(returns) if returns else 0.0,
        "net_return": cash - 1,
        "profit_factor": gains / losses if losses else (float("inf") if gains else 0.0),
        "max_drawdown": max(drawdowns, default=0.0), "total_fee_rate": total_cost,
    }
