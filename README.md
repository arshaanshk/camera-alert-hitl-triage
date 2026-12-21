# Camera Alert HITL Triage

End-to-end analytics pipeline for human-in-the-loop (HITL) review of retail camera alerts: input validation, SQLite audit logging, KPI/threshold SQL, summary export, and decision memo.

## Architecture
`data/sample_alerts.csv` -> `scripts/simulate_triage.py` -> SQLite (`outputs/triage.db`) + `outputs/triage_summary.csv` -> `sql/triage_kpis.sql` -> `docs/evaluation_report.md`

## Structure
- `data/sample_alerts.csv` — synthetic alert events, reviewer roles, outcomes, and review durations
- `scripts/simulate_triage.py` — stdlib validator, SLA breach flagger (`> 180s`), and SQLite/CSV pipeline
- `sql/triage_kpis.sql` — store/zone FPR, confidence buckets, and `0.65` threshold simulation
- `outputs/triage_summary.csv` — exported store-level triage summary
- `docs/evaluation_report.md` — product findings and rollout recommendation

## How to Run
```bash
python scripts/simulate_triage.py
