# H2X Project Status — Hindi/Hinglish

**Checkpoint:** H2X-CP-0003 | **Date:** 18 December 2026  
**Phase:** P1 — Public market-data collection readiness  
**Canonical repo:** [aists-btcusdt-research-runner](https://github.com/manish91082-coder/aists-btcusdt-research-runner)  
**H2X folder:** H2X_HOURLY_DOUBLE/

## Mission lock

10 USDT se start karke har completed UTC hour mein us hour ke start ki reconciled equity ka **2.00× net realized target**. Reference ladder: 10 → 20 → 40 → 80 → 160 → 320. Target ko change nahi kiya gaya. Yeh mission objective hai, guaranteed return ya forecast nahi.

## Current verified status

| Workstream | Status |
|---|---|
| 2×/hour objective and definitions | LOCKED |
| Continuity, operating rules and machine-readable state | COMMITTED |
| H2X math and collector unit tests | PASS: 11/11 |
| Full repository smoke CI | PASS |
| Parent deterministic tests | PASS: 48 tests |
| Parent document checks | PASS |
| Protected-path cleanup audit | PASS: 0 deletion candidates |
| Binance public-data collector | CODE COMMITTED; first scheduled snapshot pending |
| Hourly GitHub Actions workflow | ACTIVE; first scheduled data run pending |
| Historical dataset integrity | NOT STARTED |
| Cost-aware strategy backtest | NOT STARTED |
| Out-of-sample edge | NOT ESTABLISHED |
| Forward paper trading | NOT STARTED |
| Live trading | DISABLED |

## CI history (failures retained)

1. [50206154951](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206154951): first run failed because the spread test fixture expected 9.995005 instead of the correct rounded 9.995002 bps. The test was corrected.
2. [50206346423](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206346423): 10/10 H2X tests passed; separate parent-document check failed. It was replaced with explicit diagnostic Python checks, not weakened.
3. [50206589226](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206589226): full smoke SUCCESS.
4. [50206722229](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206722229): latest code validation SUCCESS. H2X 11/11 tests passed, parent 48/48 tests passed, document checks passed, cleanup audit reported zero deletion candidates.

Execution logs preserve each failure, correction and successful rerun.

## Binance public market-data verification

Current Spot exchange metadata checked in this session:
- BTCUSDT, ETHUSDT, BNBUSDT and SOLUSDT: TRADING and Spot enabled.
- Each showed a 5 USDT minimum-notional filter in the current query.
- This is exchange metadata, not a buy recommendation. Re-query symbol filters before any future order.
- The collector now prioritizes Binance's documented unauthenticated market-data-only host: https://data-api.binance.vision. No API key is required for those public endpoints.
- Binance regular Spot fee reference checked 18-Dec-2026: 0.10% maker/taker; eligible BNB-discount column 0.075%. The actual user's account tier/discount must be verified before any execution simulation.

## Zero-cost stack

- Public GitHub repo + standard GitHub-hosted runner.
- Binance public REST market data.
- Python standard library.
- Compact daily JSONL snapshots committed to Git.
- No paid VPS, private runner, paid API, local laptop dependency or paid database in this phase.

GitHub scheduled events can be delayed/dropped during platform load; the workflow is set to UTC minute 17, not minute 00. Public repo inactivity can disable cron workflows after 60 days, so future continuity checks must verify the workflow remains active.

## Next execution gate

1. Verify the first H2X hourly scheduled run and the committed JSONL snapshot.
2. Validate per-symbol completeness, freshness, filter schema and spread calculations.
3. Build historical data manifest and integrity reports.
4. Pre-register baseline strategy hypotheses and realistic execution costs.
5. Only after backtest and out-of-sample acceptance, start 30-day forward paper validation.

No market snapshot has yet been attributed to a successful scheduled Actions run. No Binance private account balance has been verified. No exchange orders have been placed.
