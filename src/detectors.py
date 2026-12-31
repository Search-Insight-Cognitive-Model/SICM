from src.signal_field import make_signal


def detect_reasoning(text: str) -> dict:
    t = text.lower()
    if "why" in t or "because" in t:
        return make_signal(True, label="causal")
    if "how" in t:
        return make_signal(True, label="procedural")
    if "figure out" in t:
        return make_signal(True, label="analytical")
    return make_signal(False)


def detect_curiosity(text: str) -> dict:
    t = text.lower()
    if "what if" in t:
        return make_signal(True, label="hypothetical")
    if "what" in t or "wonder" in t:
        return make_signal(True, label="exploratory")
    if "could" in t or "maybe" in t:
        return make_signal(True, label="speculative")
    return make_signal(False)


def detect_insight(text: str) -> dict:
    t = text.lower()
    if "i see" in t or "realize" in t:
        return make_signal(True, label="reframing")
    if "oh" in t or "wait" in t:
        return make_signal(True, label="emerging")
    return make_signal(False)


def detect_affect(text: str) -> dict:
    t = text.lower()
    if "frustrated" in t or "annoying" in t:
        return make_signal(True, label="frustration")
    if "upset" in t:
        return make_signal(True, label="distress")
    if "confused" in t:
        return make_signal(True, label="confusion")
    return make_signal(False)


def detect_prosody(text: str) -> dict:
    # Placeholder: text-only prosody detection
    if "..." in text:
        return make_signal(True, label="hesitation")
    if any(w.isupper() and len(w) > 1 for w in text.split()):
        return make_signal(True, label="emphasis")
    return make_signal(False)
