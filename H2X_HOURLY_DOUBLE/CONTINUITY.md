# H2X Mission Continuity Anchor

**Checkpoint:** H2X-CP-0006  
**Date:** 2026-12-18  
**User response language:** Normal Hindi / Hinglish.

## Immutable mission
Initial reference capital 10 USDT. At each completed UTC hour, target net realized/reconciled equity >= 2.00× that hour's starting equity. Reference ladder: 10 → 20 → 40 → 80 → 160 → ... . Fees, spread and exit costs count. Unrealized P&L does not. Missed hours remain MISSED. This is an objective, not a guarantee.

## New repository separation
User explicitly requires H2X to be completely separate from all previous projects and old research. No development or market-data collection should continue in the previous repository.

**Intended new canonical repository:** `manish91082-coder/h2x-hourly-double-binance`  
**Destination status:** NOT CREATED at this checkpoint.  
**Current old-repo H2X folder:** archival transfer source only, not an active development home.

## Old repository workflow freeze — 2026-12-18
- Previous repository: `manish91082-coder/aists-btcusdt-research-runner`.
- Identified all 14 files under `.github/workflows/`.
- All 14 workflow event blocks were changed to a push filter on unreachable branch `__paused_old_repository_2026_12_18__`.
- Scheduled, manual workflow dispatch, pull-request and normal main-branch push triggers have been removed.
- H2X hourly market-watch workflow is paused too.
- GitHub Actions run-list verification reported 0 queued/in-progress runs after the pause.
- No workflow source, research code, raw data, commits or Git history were deleted.
- This is a reversible trigger pause; do not re-enable any workflow in the old repository.

## Previous H2X implementation baseline (archive only)
- Objective docs, mission state, operating rules, research plan, math engine, public-data collector and tests are preserved here.
- Last full smoke run before freeze: [50207147238 SUCCESS](https://github.com/manish91082-coder/aists-btcusdt-research-runner/actions/runs/50207147238).
- H2X unit tests 15/15 and parent tests 48/48 passed in that run.
- Historical backtest: NOT STARTED.
- Out-of-sample edge: NOT ESTABLISHED.
- Forward paper test: NOT STARTED.
- Live trading: DISABLED.
- No Binance private account was accessed and no exchange orders were placed.

## GitHub connector capability boundary
The current GitHub connection supports reading/updating files and commits in existing repositories. It does not expose creating a repository, disabling Actions via the workflow-disable API or cancelling runs. At freeze time no active runs existed, so there were none to cancel. Destination creation needs one-time owner action through GitHub UI.

## Next required action
Create an empty public repository under `manish91082-coder` named `h2x-hourly-double-binance`. Then transfer ONLY the H2X files into its root, update all canonical paths, and restore only:
1. H2X deterministic test CI;
2. H2X hourly public market-data collector;
3. H2X mission continuity/state/risk rules/execution logs.

Never migrate or re-enable old ₹10-crore, Dual AI Studio, HD-03/HD-04, Supabase research or unrelated workflows.

## No-drift handoff rule
If the new destination repository is not yet created, do not resume H2X execution or scheduled market watch in the old repository. Start every next session by reading `CONTINUITY.md` and `MISSION_STATE.json` from the dedicated repository once migrated.
