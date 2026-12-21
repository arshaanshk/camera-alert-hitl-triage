# Camera Alert HITL Triage

Analytics and workflow specification for human-in-the-loop (HITL) review of retail camera alerts, focused on reviewer queues, confidence thresholds, and false-positive tracking.

## Structure
- `data/sample_alerts.csv` — sample alert events and reviewer outcomes
- `sql/triage_kpis.sql` — SQL queries for false-positive rate, backlog, and confidence-bucket review

## Core Metrics
- **False-Positive Rate (FPR)**: `false_positive / (confirmed + false_positive)`
- **Queue Backlog**: count of `pending` alerts awaiting operator review
- **Low-Confidence Review Share**: share of alerts below threshold (e.g. `< 0.65`) routed for manual check

## Limitations & Next Steps
- Uses synthetic sample rows rather than live VMS/camera streams or PII.
- Next step: connect reviewer timestamps to measure SLA breach rates and tune per-zone thresholds.
