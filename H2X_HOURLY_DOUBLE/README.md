# H2X — Archived Source Copy

**ARCHIVE ONLY. This folder is no longer the canonical or active H2X project.**

**Canonical repository:** [manish91082-coder/h2x-hourly-double-binance-](https://github.com/manish91082-coder/h2x-hourly-double-binance-)  
**Current checkpoint:** H2X-CP-0008 | 18 December 2026.

The project owner created the separate H2X repository and the H2X-only migration is complete. Do not develop, schedule collection, or run new work from this archive.

## Historical mission objective
Initial reference capital 10 USDT. At every completed UTC hour, the objective is at least 2.00× net realized/reconciled equity from that hour's reconciled starting equity. Fees, spread, slippage and exit costs count; unrealized profit does not. This is an objective, not a guarantee.

## Migration and verification
- Dedicated repository: [manish91082-coder/h2x-hourly-double-binance-](https://github.com/manish91082-coder/h2x-hourly-double-binance-).
- H2X-only documents, state, public-data collector, math engine, tests and dated execution logs were transferred.
- Dedicated-repository CI run [50226699735](https://github.com/manish91082-coder/h2x-hourly-double-binance-/actions/runs/50226699735): SUCCESS, Python 3.12 compile PASS, 15/15 H2X tests PASS.
- Dedicated-repository follow-up CI [50226848826](https://github.com/manish91082-coder/h2x-hourly-double-binance-/actions/runs/50226848826): SUCCESS.
- New H2X deterministic CI and public hourly observer workflows were verified active.
- First dedicated-repository market snapshot remains pending.

## Old repository freeze
All 14 workflow trigger blocks in this repository were paused on 18 December 2026. H2X's old market-watch workflow is also paused. The source code and history are preserved for audit only. Do not re-enable any workflow here.

## Safety
No private Binance account credentials, no order placement, and no live trading. Historical backtest and out-of-sample edge remain unverified. No forced entries, Martingale, averaging down, borrowing, margin or leverage.
