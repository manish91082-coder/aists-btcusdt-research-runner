# H2X: 10 USDT → 2× per UTC hour

**Repository state:** FROZEN ARCHIVE — pending transfer to a dedicated repository.
**Intended destination:** manish91082-coder/h2x-hourly-double-binance (not yet created).
**Old repository automation:** PAUSED. Do not resume H2X or prior research workflows here.

## Locked objective
Start with 10 USDT. At the end of every completed UTC hour, net realized/reconciled equity must be at least 2.00× the equity at that hour's start. Reference ladder: 10 → 20 → 40 → 80 → 160 → 320 USDT. Fees, spread and liquidation/exit costs count; unrealized profit does not. This is a mission objective, not a guarantee.

## Separation requirement
H2X must live in its own GitHub repository, completely separate from prior research and projects. This copy is preserved only as an archival transfer source until the new repository exists. Do not perform further strategy development, scheduled data collection or execution here.

## What this archive contains
- Mission objective and operating rules.
- Continuity anchor and machine-readable state.
- Deterministic hourly target math.
- Public Binance market-data collector.
- Unit tests and research validation plan.
- Prior dated execution logs.

## Old repository freeze
On 2026-12-18, all 14 workflow files in the old repository were changed to use only a push filter on the unreachable branch `__paused_old_repository_2026_12_18__`. Schedule, manual dispatch, pull-request and normal-main-push triggers are removed. No workflow files, code, data or Git history were deleted. At the time of verification, there were zero queued/in-progress Actions runs.

## One-time destination setup
Create an empty public GitHub repository named `h2x-hourly-double-binance` under `manish91082-coder`. Then transfer this folder's contents into the new repository root, set its own continuity and CI, and restore only H2X's public-data workflow. Never re-enable old-research workflows.

## Safety
No forced trades, Martingale, averaging down, borrowing, margin or leverage. Live trading stays disabled until independent research gates and separate authorization pass.
