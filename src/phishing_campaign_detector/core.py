from __future__ import annotations

def classify(text: str) -> dict[str, object]:
    t = text.lower().strip()
    score = 0.1
    if "admin" in t:
        score += 0.2
    if "token" in t or "secret" in t:
        score += 0.25
    if "public" in t or "internet" in t:
        score += 0.2
    score = min(score, 1.0)

    level = "low"
    if score >= 0.75:
        level = "critical"
    elif score >= 0.5:
        level = "high"
    elif score >= 0.3:
        level = "medium"

    return {"level": level, "score": round(score, 3), "summary": "Classifies campaign message indicators into risk levels for analyst queues."}
