"""Public Binance Spot market-data client; no account credentials required."""

from datetime import datetime, timezone

import httpx

from nexus_quant.models import Candle


class BinancePublicClient:
    def __init__(self, base_url: str = "https://api.binance.com", timeout: float = 10.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def exchange_info(self) -> dict:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(f"{self.base_url}/api/v3/exchangeInfo")
            response.raise_for_status()
            return response.json()

    async def klines(self, symbol: str, interval: str = "5m", limit: int = 500) -> list[Candle]:
        if not 1 <= limit <= 1000:
            raise ValueError("Binance kline limit must be between 1 and 1000")
        params = {"symbol": symbol.upper(), "interval": interval, "limit": limit}
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(f"{self.base_url}/api/v3/klines", params=params)
            response.raise_for_status()
            rows = response.json()

        candles: list[Candle] = []
        for row in rows:
            candles.append(
                Candle(
                    symbol=symbol.upper(),
                    interval=interval,
                    open_time=datetime.fromtimestamp(row[0] / 1000, tz=timezone.utc),
                    close_time=datetime.fromtimestamp(row[6] / 1000, tz=timezone.utc),
                    open=float(row[1]),
                    high=float(row[2]),
                    low=float(row[3]),
                    close=float(row[4]),
                    volume=float(row[5]),
                )
            )
        return candles
