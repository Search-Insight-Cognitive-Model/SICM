def make_signal(active: bool, label: str = None, confidence: float = None) -> dict:
    return {
        "active": bool(active),
        "label": label,
        "confidence": confidence,
    }


def is_active(signals: dict, key: str) -> bool:
    entry = signals.get(key)
    if isinstance(entry, dict):
        return bool(entry.get("active", False))
    return bool(entry)


def get_label(signals: dict, key: str):
    entry = signals.get(key)
    if isinstance(entry, dict):
        return entry.get("label")
    return None


def build_signal_field(text: str) -> dict:
    from src.detectors import (
        detect_reasoning,
        detect_curiosity,
        detect_insight,
        detect_affect,
        detect_prosody,
    )

    return {
        "reasoning": detect_reasoning(text),
        "curiosity": detect_curiosity(text),
        "insight": detect_insight(text),
        "affect": detect_affect(text),
        "prosody": detect_prosody(text),
    }
