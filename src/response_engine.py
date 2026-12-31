from src.signal_field import is_active, get_label


def generate_response(signals, text, memory, timeline, expansion=None, domain_summary=None, meta_guidance=None):
    if meta_guidance:
        return meta_guidance
    if expansion:
        return expansion

    patterns = timeline.detect_long_term_patterns()
    if "recurring_affect" in patterns and is_active(signals, "affect"):
        return "I've noticed emotional tension across our whole conversation. Want to explore what's underneath it?"
    if "persistent_curiosity" in patterns and is_active(signals, "curiosity"):
        return "Your curiosity has been a strong theme today. What new angle are you considering now?"
    if "multiple_insights" in patterns and is_active(signals, "insight"):
        return "You've had several realizations along the way. What stands out most right now?"
    if "deepening_reasoning" in patterns and is_active(signals, "reasoning"):
        return "Your reasoning has been growing more complex. Want to explore the deeper implications?"

    recent = memory.recent_signals(3)
    if len(recent) >= 2 and any(is_active(s, "affect") for s in recent[:-1]) and is_active(signals, "affect"):
        return "I'm sensing ongoing frustration. Want to slow down and look at what's causing it?"

    if len(memory.history) >= 2 and is_active(memory.history[-2]["signals"], "affect") and is_active(signals, "insight"):
        return "It looks like something clicked after a tough moment. What helped you see it?"

    if is_active(signals, "affect"):
        return "I can hear some emotion in what you're saying. Want to talk through it?"
    if is_active(signals, "insight"):
        return "It sounds like you're noticing something important. What realization are you having?"
    if is_active(signals, "reasoning"):
        label = get_label(signals, "reasoning")
        if label == "causal":
            return "You're exploring causes. Want to examine deeper mechanisms or alternative explanations?"
        if label == "procedural":
            return "Let's break this down step by step so the process becomes clearer."
        return "You're working through the logic. Want to break it down together?"
    if is_active(signals, "curiosity"):
        label = get_label(signals, "curiosity")
        if label == "hypothetical":
            return "You're forming hypotheses. Should we test one or refine it?"
        return "You're exploring possibilities. What direction are you thinking about?"
    if is_active(signals, "prosody"):
        return "I sense a pause or hesitation. What's on your mind?"
    if domain_summary:
        return domain_summary
    return "Tell me more about what you're thinking."
