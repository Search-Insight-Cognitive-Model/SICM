from src.signal_field import is_active


def detect_stuck_state(timeline):
    entries = timeline.get_all()
    if len(entries) < 4:
        return None
    last_four = entries[-4:]
    if all(is_active(e["signals"], "affect") for e in last_four):
        return "affect_stuck"
    if all(is_active(e["signals"], "reasoning") for e in last_four):
        return "reasoning_loop"
    if len(entries) >= 10 and not any(is_active(e["signals"], "insight") for e in entries[-10:]):
        return "insight_block"
    if all(is_active(e["signals"], "prosody") for e in last_four):
        return "hesitation_stuck"
    return None


def recommend_expansion(stuck_state):
    if stuck_state == "affect_stuck":
        return "Maybe try stepping into a calmer domain like nature, art, or storytelling to reset your thinking."
    if stuck_state == "reasoning_loop":
        return "You might benefit from switching to a creative field like design, metaphor, or analogy to break the loop."
    if stuck_state == "insight_block":
        return "Exploring adjacent fields — psychology, systems theory, or pattern recognition — might spark a new realization."
    if stuck_state == "hesitation_stuck":
        return "Try shifting to a broader perspective like goals, values, or long-term vision to regain clarity."
    return None
