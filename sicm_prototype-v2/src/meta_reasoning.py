from src.signal_field import is_active


def detect_meta_pattern(timeline):
    entries = timeline.get_all()
    if len(entries) < 6:
        return None
    reasoning_seq = [is_active(e["signals"], "reasoning") for e in entries]
    curiosity_seq = [is_active(e["signals"], "curiosity") for e in entries]
    affect_seq = [is_active(e["signals"], "affect") for e in entries]
    insight_seq = [is_active(e["signals"], "insight") for e in entries]

    if reasoning_seq[-5:].count(True) >= 4 and insight_seq[-10:].count(True) == 0:
        return "analysis_loop"
    if curiosity_seq[-6:].count(True) >= 5 and insight_seq[-10:].count(True) == 0:
        return "aimless_exploration"
    if affect_seq[-6:].count(True) >= 4:
        return "affect_interference"
    if insight_seq[-1] and affect_seq[-2]:
        return "post_insight_uncertainty"
    if reasoning_seq[-3:].count(True) == 3 and curiosity_seq[-10:].count(True) == 0:
        return "premature_narrowing"
    return None


def meta_reasoning_guidance(pattern):
    if pattern == "analysis_loop":
        return "It looks like you're analyzing deeply but not getting traction. Try shifting from logic to analogy or metaphor to open new pathways."
    if pattern == "aimless_exploration":
        return "You've been exploring widely without landing on a direction. Try choosing one promising thread and following it more intentionally."
    if pattern == "affect_interference":
        return "Emotion seems to be shaping your thinking. It might help to pause and name what you're feeling before continuing."
    if pattern == "post_insight_uncertainty":
        return "You had a realization recently, and now things feel unclear. Try articulating what changed — it often stabilizes the insight."
    if pattern == "premature_narrowing":
        return "You're narrowing quickly. It might help to zoom out and consider alternative frames before committing to one."
    return None
