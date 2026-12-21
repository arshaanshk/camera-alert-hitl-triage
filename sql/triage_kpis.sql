-- 1. Store and zone triage summary
SELECT
    store_id,
    camera_zone,
    COUNT(*) AS total_alerts,
    SUM(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) AS pending_alerts,
    SUM(CASE WHEN status = 'confirmed' THEN 1 ELSE 0 END) AS confirmed_alerts,
    SUM(CASE WHEN status = 'false_positive' THEN 1 ELSE 0 END) AS false_positives,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'false_positive' THEN 1 ELSE 0 END)
        / NULLIF(SUM(CASE WHEN status IN ('confirmed', 'false_positive') THEN 1 ELSE 0 END), 0),
        1
    ) AS false_positive_rate_pct
FROM alerts_triage
GROUP BY store_id, camera_zone
ORDER BY false_positive_rate_pct DESC, pending_alerts DESC;

-- 2. Confidence bucket check for threshold tuning
SELECT
    CASE
        WHEN confidence < 0.50 THEN 'low (<0.50)'
        WHEN confidence < 0.75 THEN 'mid (0.50-0.74)'
        ELSE 'high (>=0.75)'
    END AS confidence_bucket,
    COUNT(*) AS alerts_count,
    ROUND(AVG(confidence), 2) AS avg_confidence
FROM alerts_triage
GROUP BY 1
ORDER BY avg_confidence ASC;

-- 3. Threshold simulation: 0.65 cutoff guardrail check
SELECT
    CASE WHEN confidence >= 0.65 THEN 'queue_high_conf' ELSE 'hold_or_suppress' END AS policy_bucket,
    COUNT(*) AS alerts_count,
    SUM(CASE WHEN status = 'confirmed' THEN 1 ELSE 0 END) AS confirmed_alerts,
    SUM(CASE WHEN status = 'false_positive' THEN 1 ELSE 0 END) AS false_positives
FROM alerts_triage
GROUP BY 1;
