from src.signal_field import build_signal_field
from src.memory import Memory
from src.timeline import CognitiveTimeline
from src.expansion import detect_stuck_state, recommend_expansion
from src.domain_map import map_signals_to_domains, summarize_domains
from src.meta_reasoning import detect_meta_pattern, meta_reasoning_guidance
from src.response_engine import generate_response


class SICMAgent:
    def __init__(self):
        self.memory = Memory()
        self.timeline = CognitiveTimeline()

    def step(self, user_input: str) -> dict:
        signals = build_signal_field(user_input)
        self.memory.add(user_input, signals)
        self.timeline.add(user_input, signals)

        stuck_state = detect_stuck_state(self.timeline)
        expansion = recommend_expansion(stuck_state)

        domains = map_signals_to_domains(signals)
        domain_summary = summarize_domains(domains)

        meta_pattern = detect_meta_pattern(self.timeline)
        meta_guidance = meta_reasoning_guidance(meta_pattern)

        response = generate_response(
            signals,
            user_input,
            self.memory,
            self.timeline,
            expansion,
            domain_summary,
            meta_guidance,
        )
        return {
            "text": user_input,
            "signals": signals,
            "style": self.timeline.infer_style(),
            "stuck_state": stuck_state,
            "meta_pattern": meta_pattern,
            "response": response,
        }


def run_cli():
    agent = SICMAgent()
    print("SICM Cognitive Agent Prototype (v2). Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("\nSession summary:", agent.timeline.summarize_timeline())
            print("Agent: Goodbye.")
            break
        result = agent.step(user_input)
        print("Agent:", result["response"])


if __name__ == "__main__":
    run_cli()
