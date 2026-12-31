from src.signal_field import is_active

DOMAIN_MAP = {
    "reasoning": ["logic", "mathematics", "systems theory", "computer science"],
    "curiosity": ["design thinking", "creative arts", "innovation studies", "exploratory research"],
    "insight": ["psychology", "cognitive science", "philosophy", "pattern recognition"],
    "affect": ["mindfulness", "storytelling", "expressive writing", "emotional intelligence"],
    "prosody": ["reflective journaling", "values clarification", "long-term visioning", "decision frameworks"],
}


def map_signals_to_domains(signals: dict):
    recommended = []
    for signal_name in signals:
        if is_active(signals, signal_name) and signal_name in DOMAIN_MAP:
            recommended.extend(DOMAIN_MAP[signal_name])
    return recommended


def summarize_domains(domains: list):
    if not domains:
        return None
    unique = sorted(set(domains))
    return "You might get new ideas by exploring fields like: " + ", ".join(unique) + "."
