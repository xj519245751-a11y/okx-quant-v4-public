# OKX Quant V4 — Public Research Snapshot

A Python-based market scanner for USDT-margined perpetual futures on OKX and Binance USDⓈ-M.

## Scope

- Reads publicly available exchange market data through CCXT.
- Screens liquid USDT perpetual markets.
- Evaluates 1-hour and 4-hour trend alignment, EMA structure, RSI, volume ratio, momentum, and pullback distance.
- Produces CSV and JSON scan reports.
- Does **not** place orders and does not require exchange API keys for the included scanners.

## Important limitations

This repository is a public research snapshot of a historical V4 project. It is not represented as a profitable strategy, investment advice, or a production-ready trading system. Scores are ranking heuristics, not probabilities of profit. Signals require independent review and risk controls.

The original private repository is maintained separately. This public repository intentionally excludes private configuration, notification credentials, historical signal ledgers, generated reports, and automation workflows pending further review.

## Requirements

- Python 3.10+
- Dependencies in `requirements.txt`

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python market_scan_v4.py
```

For Binance USDⓈ-M public market data:

```bash
python market_scan_v4_binance.py
```

Optional local settings can be created from `config/settings.example.json` and saved as `config/settings.json`. The local settings file is ignored by Git.

## Configuration

The scanners include conservative defaults. The example file documents supported parameters such as market count, 24-hour turnover threshold, RSI bands, volume ratio, and pullback distance.

## Output

Generated scan data is written under local `data/` and `reports/` directories. These generated files are excluded from version control by default.

## Safety

- No order placement or account authentication is implemented in these scanner entry points.
- Never commit API keys, notification tokens, account credentials, or private configuration.
- Review exchange terms, data quality, fees, funding, liquidity, slippage, and risk before any independent use.

## Project status

Initial public code snapshot. Tests, reproducible validation, documentation, and CI workflows will be added only after review.
