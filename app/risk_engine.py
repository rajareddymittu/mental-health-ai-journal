from typing import Dict, Tuple

def compute_risk(scores: Dict[str, float]) -> Tuple[float, str]:
    sadness = scores.get("sadness", 0.0)
    anger = scores.get("anger", 0.0)
    fear = scores.get("fear", 0.0)
    joy = scores.get("joy", 0.0)
    confidence = scores.get("confidence", 0.0)

    raw = (sadness + anger + fear) - (0.5 * joy) - (0.2 * confidence)
    risk_score = max(0.0, min(1.0, round(raw, 3)))

    if risk_score >= 0.6:
        level = "high"
    elif risk_score >= 0.3:
        level = "medium"
    else:
        level = "low"

    return risk_score, level
