import numpy as np

def failure_probability(health_score: float, anomaly_score: float) -> float:
    raw = 3.5 * health_score + 0.9 * max(0.0, anomaly_score - 2.0)
    return float(1 / (1 + np.exp(-raw)))

def rul_hours(health_score: float) -> float:
    return float(max(1.0, 72 * (1 - min(0.99, health_score))))