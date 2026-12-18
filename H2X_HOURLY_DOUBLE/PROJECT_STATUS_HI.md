# H2X Project Status — Hindi/Hinglish

**Checkpoint:** H2X-CP-0002 | **Date:** 18 December 2026
**Phase:** P1 — Public market-data collection readiness

## Mission
10 USDT se start karke har complete UTC hour mein us hour ke start ki reconciled equity ka 2× net realized target. Example: 10 → 20 → 40 → 80. Yeh fixed mission objective hai, guaranteed return ya forecast nahi.

## Verified so far
- Existing GitHub research repository identified; parent 1,000 USDT / ₹10-crore objective untouched hai.
- H2X ke liye independent folder, state file, rules, plan, math engine aur market-data collector bootstrap kiya gaya.
- Binance public Spot BTCUSDT metadata ke ek earlier snapshot mein 5 USDT min notional tha. Har symbol ke current filters dobara fetch karne honge.
- Binance official fee page par regular Spot maker/taker 0.10% / 0.10% aur eligible BNB discount 0.075% / 0.075% show hua. Account-specific rate verify karna mandatory hai.
- Existing unrelated crypto-bot README ke large backtest claims independently reproduce nahi hue; H2X unhe proof nahi maanta.

## Current status

| Workstream | Status |
|---|---|
| 2×/hour objective and definitions | LOCKED |
| Continuity and governance | CANONICAL FILES COMMITTED |
| Deterministic tests and full smoke | PASS: 10/10 H2X tests; parent docs and protected paths passed |
| Public Binance snapshot collector | Implemented; scheduled workflow active, first run pending |
| Hourly GitHub Actions workflow | ADDED, first run pending |
| Historical dataset integrity | NOT STARTED |
| Cost-aware strategy backtest | NOT STARTED |
| Out-of-sample edge | NOT ESTABLISHED |
| Forward paper trading | NOT STARTED |
| Live trading | DISABLED |

## CI audit and correction
- First smoke run: [50206154951](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206154951) failed in the H2X test step: 9/10 tests passed.
- Failure was only the fixture's expected spread value: the implementation correctly returned 9.995002 bps for bid 100.0 / ask 100.1, while the test incorrectly expected 9.995005.
- Corrected the expected value to 9.995002; full rerun is pending and H2X is not CI-verified until it passes.
- No public market snapshot was collected by this failed smoke run; no orders were placed.

## CI audit and correction
- Run [50206154951](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206154951): H2X unit-test step failed 9/10 because the fixture's expected spread value was wrong; expected value corrected from 9.995005 to 9.995002 bps.
- Follow-up [50206346423](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206346423): all 10/10 H2X tests passed, including Python compile; the separate parent document-check step failed and was replaced with a Python validator that prints the precise failed invariant. Full smoke rerun pending.
- Neither smoke run collects market data or places orders.

## Latest verified CI checkpoint
- Full smoke run [50206589226](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206589226) **SUCCESS** on commit 53fdd20f279a1fd7c0581c40dee32fceddcd3ddf.
- H2X Python compilation passed and 10/10 unit tests passed.
- Parent document assertions, cleanup allowlist audit (0 unprotected tracked-file deletion candidates), HD-03/HD-04 compile checks and parent deterministic tests all passed.
- Earlier failed runs are retained in execution logs; they are not erased.
- Collector now prioritizes Binance's documented unauthenticated market-data-only REST host, data-api.binance.vision. First scheduled market snapshot is still pending.

## Zero-cost operations
- GitHub Actions standard runner, public repository.
- Public Binance REST market data, no key.
- Python standard library.
- Daily compact JSONL snapshots committed to GitHub.
- No paid VPS, no local laptop and no paid model API for this phase.

GitHub schedule exact clock nahi hota; high load ke time runs delay/drop ho sakte hain. Workflow UTC minute 17 par schedule hoga, minute 00 par nahi.

## Next action
1. First GitHub commit aur smoke CI result verify karo.
2. First hourly public market snapshot run verify karo.
3. H2X_HOURLY_DOUBLE/data/snapshots/ mein real snapshot aur commit confirm karo.
4. 30-day data collection observe karo.
5. Uske baad historical dataset, baselines, fee/slippage model aur walk-forward tests.
