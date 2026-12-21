# Triage Evaluation Memo

## Findings
- Low-confidence alerts (`< 0.65`) drive most false positives (`ALT-102`, `ALT-104`, `ALT-107`, `ALT-109`) and SLA breaches (`> 180s`).
- `pending` items (`ALT-103`, `ALT-106`, `ALT-111`) need queue prioritization so reviewers do not waste time on low-value noise.

## Recommended Product Action
- Pilot a `0.65` confidence routing rule across `S-101`, `S-102`, and `S-103` for 2 weeks.
- Track `confirmed` recall/guardrail misses and per-zone SLA breach rate before any auto-suppression.
