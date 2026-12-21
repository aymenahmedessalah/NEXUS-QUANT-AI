"""Select liquid USDT spot symbols from Binance public 24h statistics."""
import httpx

class BinanceUniverse:
    def __init__(self, base_url: str = "https://api.binance.com", timeout: float = 10.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def liquid_usdt_symbols(self, min_quote_volume: float = 5_000_000,
                                  limit: int = 30) -> list[dict]:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            info_response = await client.get(f"{self.base_url}/api/v3/exchangeInfo")
            info_response.raise_for_status()
            ticker_response = await client.get(f"{self.base_url}/api/v3/ticker/24hr")
            ticker_response.raise_for_status()
        tradable = {
            item["symbol"] for item in info_response.json()["symbols"]
            if item.get("status") == "TRADING"
            and item.get("quoteAsset") == "USDT"
            and item.get("isSpotTradingAllowed", False)
        }
        candidates = []
        for ticker in ticker_response.json():
            symbol = ticker.get("symbol")
            if symbol not in tradable:
                continue
            quote_volume = float(ticker.get("quoteVolume", 0))
            if quote_volume < min_quote_volume:
                continue
            candidates.append({
                "symbol": symbol,
                "quote_volume_24h": quote_volume,
                "price_change_percent_24h": float(ticker.get("priceChangePercent", 0)),
                "weighted_avg_price": float(ticker.get("weightedAvgPrice", 0)),
                "count": int(ticker.get("count", 0)),
            })
        return sorted(candidates, key=lambda item: item["quote_volume_24h"], reverse=True)[:limit]
