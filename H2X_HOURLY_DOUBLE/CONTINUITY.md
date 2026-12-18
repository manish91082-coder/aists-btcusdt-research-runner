# H2X Mission Continuity Anchor

**Checkpoint:** H2X-CP-0005
**Date:** 2026-12-18
**Canonical repository:** manish91082-coder/aists-btcusdt-research-runner
**Canonical folder:** H2X_HOURLY_DOUBLE/
**Latest verified smoke run:** [50206722229 SUCCESS](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206722229)
**User response language:** Normal Hindi / Hinglish.

## 1. User's immutable objective
User's stated mission: trade on Binance with initial capital 10 USDT and double the capital every hour: 10 → 20 → 40 → 80 → 160 → ...

Machine-readable source of truth: MISSION_STATE.json.

Operational definition:
1. At each UTC hour start, record reconciled starting equity.
2. Target for that hour = 2.00 × starting equity.
3. At hour close, compare against net realized/liquidation equity after commissions, spread and estimated exit costs.
4. Only fully closed and reconciled account balance counts. Unrealized P&L is excluded.
5. Record HIT or MISSED. A missed hour breaks the consecutive-hit streak. Never rewrite history or claim a missed target was reached.
6. The next hour's target is twice its actual starting equity. Also retain the original 10 × 2^n ladder as the strict uninterrupted-mission reference.

This is an objective, not a market guarantee. No known trading process can guarantee +100% net return in every hour. The system may test the objective, but must not invent profitability or force risk to make the numbers look achieved.

## 2. Repository audit and scope separation
- Existing research repository: aists-btcusdt-research-runner.
- Its root-level documents describe a separate 1,000 USDT → 1,061,120.54 USDT research objective. Preserve that project unchanged.
- Existing crypto-trading-bot-ai-based README advertises large historical results, but H2X has not independently reproduced its source datasets, fee assumptions, point-in-time universe, train/test split, fills or results. Treat those claims as UNVERIFIED until an independent audit reproduces them.
- H2X is isolated under this folder. Do not reuse another repository's strategy/result as proven evidence without its exact commit, dataset checksums, parameters, execution assumptions and test report.

## 3. Verified checkpoint facts
- Located and read the AISTS README, project status, project details, AI architecture, master research log, math helper, cleanup allowlist and smoke workflow.
- The parent project's own status says strategy profitability is not established and live trading is not authorized.
- A Binance Spot BTCUSDT exchange-metadata snapshot checked in the preceding research turn reported status TRADING and minimum notional 5 USDT. This is one pair and one dated snapshot; query current filters for every symbol and before any future order.
- Binance's official fee page observed on 2026-12-18 shows regular-user Spot maker/taker at 0.100% / 0.100%; its BNB-discount column shows 0.075% / 0.075% for eligible regular users. Apply only the fee schedule actually applicable to the account.
- The current session has public market-data access only. No private account balance or trading permissions have been verified.

## 3A. CI failure and transparent correction
- First smoke run [50206154951](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206154951) completed with failure: 9 of 10 tests passed.
- The single failure was a wrong expected value in the test fixture, not a collector calculation failure. For bid 100.0 and ask 100.1, spread calculation rounded to 6 decimals is 9.995002 bps; the fixture expected 9.995005.
- Corrected the test expectation to 9.995002. The follow-up CI rerun must pass before this bootstrap can be called CI-verified.
- No market snapshot was produced by the failed smoke run and no trade/order was placed.

## 3B. Follow-up CI result and diagnostic hardening
- Run [50206346423](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206346423): H2X Python compilation passed and all 10/10 H2X unit tests passed.
- The full smoke workflow still failed in the separate parent-document validation step. The exact shell check was not identified from the log, so the validator has been replaced with equivalent explicit Python assertions that print the precise failing invariant. Requirements are not being removed or relaxed.
- Full smoke rerun is pending. Keep parent project status separate; do not mark the full CI green yet.

## 3C. Successful full smoke verification
- Run [50206589226](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206589226) completed SUCCESS on commit 53fdd20f279a1fd7c0581c40dee32fceddcd3ddf.
- H2X Python compilation and 10/10 unit tests passed.
- Parent document checks, protected-path audit, HD-03/HD-04 Python compilation and parent research deterministic tests passed.
- The earlier failed runs remain in the log history as required.
- Collector now prioritizes the documented Binance public market-data-only host data-api.binance.vision.
- First scheduled public snapshot is still pending. Do not claim a live data-collection run until its Actions run and committed snapshot are verified.

## 3D. Latest verified implementation and test result
- Latest code-validation workflow [50206722229](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206722229) completed SUCCESS on commit 9f4d70a0cc4f0f860a553aca294f3e0737a550d1.
- H2X collector/math code compiled; 11/11 H2X tests passed.
- Parent research suite: 48 tests passed. Required-document assertions passed. Protected-path audit found 0 deletion candidates.
- Collector primary URL is the official public market-data-only host data-api.binance.vision.
- Current Spot exchange metadata check showed BTCUSDT, ETHUSDT, BNBUSDT and SOLUSDT are TRADING/Spot-enabled, each with a 5 USDT minimum-notional filter. This is a time-sensitive snapshot, not an order authorization.
- The scheduled H2X workflow is active, but first scheduled snapshot and committed JSONL output remain pending.
- No private account access or exchange order occurred.

## 3E. Candle integrity hardening in progress
- Collector validation now checks UTC minute-grid alignment, exact one-minute close time, duplicate timestamps, missing intervals and out-of-order candles.
- Tests cover each case.
- Main smoke workflow now watches the H2X hourly workflow file itself and validates its cron, write permission and collector reference.
- These additions are committed under H2X-CP-0004; the CI rerun is pending. Do not mark the added checks as passed until a successful run is confirmed.

## 3F. Candle-integrity gate passed
- Run [50207147238](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50207147238) completed SUCCESS on commit 46362e2e89f03e06f67f0ce9a9b2a956dc4a3f00.
- H2X test suite: 15/15 PASS.
- Parent research deterministic tests: 48/48 PASS.
- Required document assertions and protected-path audit passed; 0 deletion candidates.
- Collector now rejects off-grid 1m timestamps, incorrect candle close-times, duplicate timestamps and missing/out-of-order candle intervals.
- Main smoke CI includes the scheduled H2X workflow path and validates its cron, write permission and collector reference.
- The separate scheduled market-data workflow is active, but first successful snapshot and JSONL commit have not yet been verified.
- No private account access or orders.

## 4. Execution state at CP-0005
- Live trading: DISABLED.
- Private Binance credentials: NOT PRESENT / NOT REQUESTED.
- Order placement: NOT IMPLEMENTED.
- Strategy edge: NOT ESTABLISHED.
- Probability of hitting 2× every hour: UNKNOWN; no guarantee.
- Market-data collector: bootstrap implementation; schedule must be confirmed by a successful workflow run.
- Capital ledger: no live account balance verified; 10 USDT is the mission's stated starting assumption, not a verified exchange balance.

## 5. Zero-cost infrastructure policy
1. GitHub public repository, standard GitHub Actions runners, Git continuity and small JSONL logs.
2. Binance public REST endpoints for public market metadata and candles.
3. Official Binance Public Data archives for personal, non-production historical research only, respecting their dataset terms.
4. Python standard library for deterministic validation, maths and simulation.
5. Add a free database only if Git storage becomes inadequate and the free-tier quotas and inactivity rules are checked.

No paid VPS, paid market feed, paid LLM API, hosted private runner, local laptop dependency or secret-bearing third-party service is required for the initial research phase. "Free" does not mean unlimited or permanent.

## 6. Continuity rules for every future turn
- Read this file and MISSION_STATE.json first.
- Read PROJECT_STATUS_HI.md and the latest execution record before deciding the next task.
- Verify the latest GitHub commit and workflow status; do not rely only on chat history.
- After each meaningful execution, update status, mission state and a dated execution log together.
- Never mark work complete without a commit/run/result URL or reproducible test output.
- Keep the 2×/hour target unchanged unless the user changes it.
- Replies to the user must remain in normal Hindi/Hinglish.
- Do not ask the user to repeat known project constraints.
