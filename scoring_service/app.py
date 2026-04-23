from fastapi import FastAPI
from pydantic import BaseModel
from kalman import Kalman1D
from model_stub import failure_probability, rul_hours

app = FastAPI(title="Garment PdM Scoring API")

filters = {}

class ScoreRequest(BaseModel):
    machine_id: str
    avg_vibration: float
    avg_temp: float
    avg_current: float
    avg_rpm: float
    fabric_type: str | None = None
    maintenance_flag: int = 0

@app.post("/score")
def score(req: ScoreRequest):
    if req.machine_id not in filters:
        filters[req.machine_id] = Kalman1D()

    obs = (
        0.5 * req.avg_vibration
        + 0.3 * (req.avg_temp / 100.0)
        + 0.2 * (req.avg_current / 10.0)
    )

    health_score, anomaly_score = filters[req.machine_id].update(obs)
    fail_prob = failure_probability(health_score, anomaly_score)
    rul = rul_hours(health_score)

    if fail_prob > 0.75:
        risk = "high"
    elif fail_prob > 0.4:
        risk = "medium"
    else:
        risk = "low"

    return {
        "machine_id": req.machine_id,
        "health_score": round(float(health_score), 4),
        "anomaly_score": round(float(anomaly_score), 4),
        "failure_probability_24h": round(float(fail_prob), 4),
        "rul_hours": round(float(rul), 2),
        "risk_level": risk
    }