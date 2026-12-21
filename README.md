# NEXUS QUANT AI

A research-first, modular quantitative intelligence platform for cryptocurrency spot markets.

## Mission

Build a multi-disciplinary market intelligence system that combines quantitative research, market microstructure, behavioral signals, news context, on-chain data (when available), and strict risk controls.

The initial target is **Binance Spot / USDT** with a small-account, fee-aware research workflow.

## Safety status

**Paper trading only.** This repository does not place live orders. Live execution is intentionally excluded until the data pipeline, backtests, paper-trading results, operational controls, and security review meet documented acceptance criteria.

Never commit API keys, API secrets, passwords, or account identifiers. Public market-data endpoints do not require credentials.

## Architecture

- `nexus_quant/data`: public market data and normalized observations
- `nexus_quant/indicators`: transparent technical and statistical features
- `nexus_quant/agents`: specialized analysis agents
- `nexus_quant/core`: evidence aggregation and decision policy
- `nexus_quant/risk`: independent risk gates and sizing
- `nexus_quant/backtesting`: historical simulation with fees and slippage
- `nexus_quant/paper`: simulated portfolio and order lifecycle
- `nexus_quant/news`: future source adapters and event classification
- `nexus_quant/onchain`: future public on-chain data adapters
- `tests`: unit and integration tests

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
python -m nexus_quant
pytest
```

## Research principles

1. Net returns must include both-side fees, spread, slippage, and applicable minimum-order constraints.
2. No forced trade frequency. No-trade is a valid decision.
3. A signal is a hypothesis, not a prediction guarantee.
4. Prevent look-ahead bias, survivorship bias, and data leakage.
5. Keep training, validation, and out-of-sample test periods separate.
6. Risk controls must be independent from strategy agents.
7. Never optimize on the final holdout set.
8. Do not treat social sentiment, news, or whale labels as ground truth.

## Initial milestones

- [x] Repository foundation and safety-first structure
- [ ] Public Binance market-data adapter
- [ ] Feature and indicator tests
- [ ] First transparent strategy baseline
- [ ] Fee-aware backtesting
- [ ] Paper portfolio and dashboard
- [ ] Multi-agent evaluation and walk-forward validation
- [ ] Live-trading readiness review (no automatic activation)

## Disclaimer

This is experimental software for research and education, not financial advice. Crypto assets are volatile and losses are possible, including loss of the entire trading balance.
