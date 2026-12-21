import pandas as pd
from nexus_quant.indicators import add_indicators

def test_indicators_add_expected_columns():
    frame = pd.DataFrame({"open": [100+i for i in range(40)],
                          "high": [101+i for i in range(40)],
                          "low": [99+i for i in range(40)],
                          "close": [100+i for i in range(40)],
                          "volume": [1000]*40})
    result = add_indicators(frame)
    assert {"ema_9", "ema_21", "rsi_14", "atr_14", "volume_sma_20"} <= set(result.columns)
    assert result["ema_9"].iloc[-1] > result["ema_21"].iloc[-1]

def test_rsi_handles_monotonic_rising_prices():
    frame = pd.DataFrame({"open": [100+i for i in range(40)],
                          "high": [101+i for i in range(40)],
                          "low": [99+i for i in range(40)],
                          "close": [100+i for i in range(40)],
                          "volume": [1000]*40})
    result = add_indicators(frame)
    assert result["rsi_14"].iloc[1:].notna().all()
    assert result["rsi_14"].iloc[-1] == 100.0
