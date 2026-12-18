# H2X: 10 USDT → 2× per UTC hour

**Status:** Research bootstrap. No strategy is proven. Live trading is disabled.

## Locked objective
Start with 10 USDT. At the end of every completed UTC hour, net realized/liquidation equity must be at least 2.00× the reconciled equity at that hour's start. The illustrative ladder is 10 → 20 → 40 → 80 → 160 → 320 USDT.

A missed hour is recorded as MISSED and breaks the consecutive-hit streak. Fees, spread and estimated exit costs are deducted. Unrealized profit does not count. This is a hard objective, not a forecast or a guaranteed market outcome.

## Scope separation
This sub-project is isolated inside the existing aists-btcusdt-research-runner repository. The parent repository's separate 1,000 USDT → ₹10-crore-equivalent research objective is not changed. Never merge the two target ledgers or overwrite their continuity files.

## First implementation
The first automated component is an hourly public-data collector using Binance Spot public REST endpoints. It records market-state snapshots for BTCUSDT, ETHUSDT, BNBUSDT and SOLUSDT. It does not generate orders, connect to a private account, or claim a strategy edge.

## Zero-cost-first stack
- Public GitHub repository and standard GitHub Actions runner.
- Binance public market-data REST endpoints; no API key for public endpoints.
- Python standard library only for the first collector and tests.
- Compact daily JSONL snapshots committed under data/snapshots/.
- No paid database, VPS, trading API or LLM API in the initial research phase.

Standard GitHub-hosted runners are free for public repositories; storage quotas and schedule reliability still have limits. The project therefore keeps compact daily snapshots in Git instead of relying on indefinite artifact retention.

## Project files
- CONTINUITY.md: continuity anchor and handoff rules.
- PROJECT_STATUS_HI.md: current status in Hinglish.
- MISSION_STATE.json: machine-readable source of truth.
- OPERATING_RULES.md: risk and governance restrictions.
- RESEARCH_PLAN.md: ordered research gates.
- math_engine.py: deterministic hourly target calculations.
- collect_market_snapshot.py: public data collector, no trading capability.

## Hard safety boundary
The objective cannot override the risk engine. No forced trade, Martingale, averaging down, borrowing, margin, Futures leverage or live orders in this phase. Live trading stays disabled until evidence gates pass and separate deployment authorization is given.
