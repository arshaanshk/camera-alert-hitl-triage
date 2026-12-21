import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "sample_alerts.csv"
OUT_DIR = ROOT / "outputs"
OUT_DIR.mkdir(exist_ok=True)
DB_PATH = OUT_DIR / "triage.db"

VALID_STATUSES = {"pending", "confirmed", "false_positive"}

with CSV_PATH.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

clean_rows = []
rejected = 0
for r in rows:
    conf = float(r["confidence"])
    status = r["status"].strip()
    if not (0.0 <= conf <= 1.0) or status not in VALID_STATUSES:
        rejected += 1
        continue
    review_sec = int(r.get("review_time_sec") or 0)
    sla_breach = 1 if (status != "pending" and review_sec > 180) else 0
    clean_rows.append((
        r["alert_id"],
        r["store_id"],
        r["camera_zone"],
        conf,
        status,
        r["reviewer_role"],
        review_sec,
        sla_breach,
    ))

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS alerts_triage")
cur.execute("""
CREATE TABLE alerts_triage (
    alert_id TEXT PRIMARY KEY,
    store_id TEXT,
    camera_zone TEXT,
    confidence REAL,
    status TEXT,
    reviewer_role TEXT,
    review_time_sec INTEGER,
    sla_breach INTEGER
)
""")
cur.executemany("INSERT INTO alerts_triage VALUES (?,?,?,?,?,?,?,?)", clean_rows)
conn.commit()

summary = cur.execute("""
SELECT
    store_id,
    COUNT(*) AS total_alerts,
    SUM(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) AS pending_alerts,
    SUM(CASE WHEN status = 'confirmed' THEN 1 ELSE 0 END) AS confirmed_alerts,
    SUM(CASE WHEN status = 'false_positive' THEN 1 ELSE 0 END) AS false_positives,
    ROUND(AVG(review_time_sec), 1) AS avg_review_sec,
    SUM(sla_breach) AS sla_breaches
FROM alerts_triage
GROUP BY store_id
ORDER BY false_positives DESC, pending_alerts DESC
""").fetchall()

with (OUT_DIR / "triage_summary.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow([
        "store_id", "total_alerts", "pending_alerts",
        "confirmed_alerts", "false_positives", "avg_review_sec", "sla_breaches"
    ])
    w.writerows(summary)

conn.close()
print(f"Loaded {len(clean_rows)} alerts (rejected={rejected}). Wrote outputs/triage_summary.csv")
