# Azure Monitor Alert Rules

## Alert 1: Low Health Score
Condition:
- health_score < 0.35

Action:
- Email maintenance lead
- Open maintenance task

## Alert 2: High Anomaly Score
Condition:
- anomaly_score > 3.0

Action:
- Send Teams / SMS notification
- Flag machine as "inspect soon"

## Alert 3: High Failure Probability
Condition:
- failure_probability_24h > 0.75

Action:
- Escalate to plant supervisor
- Recommend immediate downtime planning

## Alert 4: Missing Telemetry
Condition:
- no telemetry received for 10 minutes

Action:
- Alert operations team
- Mark device offline