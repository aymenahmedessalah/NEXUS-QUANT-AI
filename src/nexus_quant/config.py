"""Centralized configuration with safe paper-trading defaults."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    log_level: str = "INFO"
    trading_mode: str = "paper"
    quote_asset: str = "USDT"
    starting_balance: float = Field(default=25.0, gt=0)
    binance_base_url: str = "https://api.binance.com"
    binance_api_key: str = ""
    binance_api_secret: str = ""
    taker_fee_rate: float = Field(default=0.001, ge=0, lt=0.1)
    maker_fee_rate: float = Field(default=0.001, ge=0, lt=0.1)
    estimated_slippage_rate: float = Field(default=0.0005, ge=0, lt=0.1)
    max_daily_loss_rate: float = Field(default=0.02, gt=0, le=0.1)
    max_risk_per_trade_rate: float = Field(default=0.005, gt=0, le=0.02)


settings = Settings()
