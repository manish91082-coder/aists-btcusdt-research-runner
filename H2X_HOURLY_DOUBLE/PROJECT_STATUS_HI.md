# H2X Project Status — Hindi/Hinglish

**Checkpoint:** H2X-CP-0004 | **Date:** 18 December 2026  
**Phase:** P1 — Public market-data integrity hardening  
**Canonical repo:** [aists-btcusdt-research-runner](https://github.com/manish91082-coder/aists-btcusdt-research-runner)  
**H2X folder:** H2X_HOURLY_DOUBLE/

## Mission lock

10 USDT se start karke har completed UTC hour mein us hour ke start ki reconciled equity ka **2.00× net realized target**. Reference ladder: 10 → 20 → 40 → 80 → 160 → 320. Target fixed hai; guaranteed market outcome nahi.

## Verified baseline

| Workstream | Status |
|---|---|
| 2×/hour objective and definitions | LOCKED |
| Continuity, operating rules and machine-readable state | COMMITTED |
| Previous H2X code validation | PASS: 11/11 tests |
| Previous parent research suite | PASS: 48/48 tests |
| Parent document checks | PASS |
| Protected-path cleanup audit | PASS: 0 deletion candidates |
| Public Binance data-only API host | Configured as primary |
| Hourly collector workflow | ACTIVE; first scheduled snapshot pending |
| Historical data integrity | NOT STARTED |
| H2X strategy backtest / out-of-sample edge | NOT STARTED / NOT ESTABLISHED |
| Forward paper trading | NOT STARTED |
| Live trading | DISABLED |

## Latest verified workflow evidence

- [50206722229](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206722229): H2X 11/11 and parent 48/48 tests passed; docs and protected-path checks passed.
- [50206916353](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50206916353): documentation/continuity-sync smoke run succeeded.
- Prior failures and fixes are retained in dated execution logs.

## Current hardening change (CI pending)

Collector ab ek valid data set ke liye:
- 60 fully closed one-minute candles maangta hai.
- UTC minute-grid alignment verify karta hai.
- Expected one-minute closeTime verify karta hai.
- Duplicate timestamps reject karta hai.
- Missing/out-of-order minute intervals reject karta hai.
- Binance's documented public market-data-only host data-api.binance.vision ko primary rakhta hai.

Smoke CI ab scheduled workflow YAML ko bhi watched paths aur required-file checks mein include karta hai. Is commit ka complete rerun pending hai; new tests pass hone se pehle hardening ko verified nahi maana jayega.

## Binance Spot constraints checked this session

BTCUSDT, ETHUSDT, BNBUSDT and SOLUSDT metadata showed TRADING / Spot-enabled and 5 USDT minimum notional for each. Ye time-sensitive pair filters hain; future order se pehle re-query mandatory. Isliye 10 USDT capital par notional, fees, spread aur stop distance ka combined risk test bahut strict rahega.

## Zero-cost stack and caveats

- Public GitHub repo + standard GitHub-hosted runners.
- Binance unauthenticated public market-data REST API.
- Python standard library.
- Small JSONL snapshot logs committed to Git.
- No paid VPS, private runner, LLM API, local laptop or paid database in this phase.

GitHub scheduled runs delay/drop ho sakte hain; cron UTC minute 17 par hai. Public repositories mein 60 din repo activity na ho to scheduled workflows auto-disable ho sakte hain, isliye continuity check mein workflow active state verify karna mandatory hai.

## Next gate

1. This commit's smoke CI must pass.
2. First hourly H2X snapshot run and JSONL commit verify karo.
3. At least 30 days market-data coverage, missing rows, schema and execution costs evaluate karo.
4. Historical data integrity and preregistered baseline tests build karo.

No scheduled market snapshot is claimed yet. No private account or exchange order access has been used.
