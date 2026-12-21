"""Transparent, deterministic indicators used as research features."""

import pandas as pd


def add_indicators(frame: pd.DataFrame) -> pd.DataFrame:
    required = {"open", "high", "low", "close", "volume"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing OHLCV columns: {sorted(missing)}")
    if frame.empty:
        return frame.copy()

    result = frame.copy()
    close = result["close"].astype(float)
    result["ema_9"] = close.ewm(span=9, adjust=False).mean()
    result["ema_21"] = close.ewm(span=21, adjust=False).mean()
    delta = close.diff()
    gains = delta.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    losses = (-delta.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    relative_strength = gains / losses.replace(0, float("nan"))
    rsi = 100 - (100 / (1 + relative_strength))
    rsi = rsi.mask((losses == 0) & (gains > 0), 100.0)
    rsi = rsi.mask((gains == 0) & (losses > 0), 0.0)
    rsi = rsi.mask((gains == 0) & (losses == 0), 50.0)
    result["rsi_14"] = rsi
    result["volume_sma_20"] = result["volume"].astype(float).rolling(20).mean()
    previous_close = close.shift(1)
    true_range = pd.concat(
        [
            result["high"].astype(float) - result["low"].astype(float),
            (result["high"].astype(float) - previous_close).abs(),
            (result["low"].astype(float) - previous_close).abs(),
        ],
        axis=1,
    ).max(axis=1)
    result["atr_14"] = true_range.ewm(alpha=1 / 14, adjust=False).mean()
    return result
