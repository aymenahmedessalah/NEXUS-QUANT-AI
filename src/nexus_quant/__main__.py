"""Run NEXUS QUANT AI in safe research mode."""
from nexus_quant.config import settings

def main() -> None:
    print("NEXUS QUANT AI")
    print(f"Environment: {settings.app_env}")
    print(f"Mode: {settings.trading_mode}")
    print(f"Quote asset: {settings.quote_asset}")
    print(f"Paper starting balance: {settings.starting_balance:.2f} {settings.quote_asset}")
    print("Live order execution: DISABLED")
    print("Research mode only; connect public market data and run tests.")

if __name__ == "__main__":
    main()
