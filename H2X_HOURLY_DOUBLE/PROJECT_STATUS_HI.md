# H2X Project Status — Hindi/Hinglish

**Checkpoint:** H2X-CP-0001 | **Date:** 18 December 2026
**Phase:** P0 — Canonical continuity and safe bootstrap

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
| Continuity and governance | BOOTSTRAP |
| Deterministic hourly math | IMPLEMENTED, CI pending |
| Public Binance snapshot collector | IMPLEMENTED, first run pending |
| Hourly GitHub Actions workflow | ADDED, first run pending |
| Historical dataset integrity | NOT STARTED |
| Cost-aware strategy backtest | NOT STARTED |
| Out-of-sample edge | NOT ESTABLISHED |
| Forward paper trading | NOT STARTED |
| Live trading | DISABLED |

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
