import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.agent import SICMAgent

SCENARIOS = [
    {
        "name": "1. Single-Turn Keyword Traps",
        "turns": [
            ("What time is it?", "FALSE POSITIVE", "Routine lookup triggers curiosity ('what')"),
            ("Oh, I forgot to mute my mic.", "FALSE POSITIVE", "Social/audio slip triggers insight ('oh')"),
            ("Wait—can you repeat that?", "FALSE POSITIVE", "Repair request triggers insight ('wait')"),
            ("I'm not frustrated, just checking.", "FALSE POSITIVE", "Substring ignores negation ('frustrated')"),
        ],
    },
    {
        "name": "2. Struggle -> Insight Arc",
        "turns": [
            ("I don't get why this keeps failing.", "HIT", "Starts reasoning baseline (causal)"),
            ("Still confused about how the pieces fit.", "HIT", "Fires affect (confusion) + reasoning (procedural)"),
            ("This is getting annoying.", "HIT", "Escalates ongoing affect (frustration)"),
            ("Oh wait, I see—the loop runs before the state updates.", "HIT", "Detects insight (reframing) after affect"),
        ],
    },
    {
        "name": "3. Stuckness & Expansion Thresholds",
        "turns": [
            ("Why does step one fail?", "HIT", "Reasoning turn 1 (below 4-turn threshold)"),
            ("Why does step two fail?", "HIT", "Reasoning turn 2 (below 4-turn threshold)"),
            ("Why does step three fail?", "HIT", "Reasoning turn 3 (below 4-turn threshold)"),
            ("Why does the fourth check still fail?", "HIT", "Crosses 4-turn reasoning_loop threshold"),
        ],
    },
    {
        "name": "4. Meta-Reasoning & User Error Correction",
        "turns": [
            ("Why does A lead to B?", "HIT", "Analytical turn 1"),
            ("How does B trigger C?", "HIT", "Analytical turn 2"),
            ("Because C depends on A, right?", "HIT", "Analytical turn 3"),
            ("Why is C different here?", "HIT", "Analytical turn 4"),
            ("How do we verify A?", "HIT", "Analytical turn 5"),
            ("No, you misread my point—I wasn't asking for a cause, I was testing a boundary.", "INTERRUPTED FLOW", "No correction/error_report signal; meta_reasoning fires loop"),
        ],
    },
    {
        "name": "5. Voice-Native / Prosody Gap",
        "turns": [
            ("I think that works", "MISSED", "Audio had 2.2s pause & trailing pitch; text-only misses it"),
            ("SO THAT'S IT", "HIT", "ALL-CAPS proxy fires prosody (emphasis), though not real acoustic insight"),
        ],
    },
]


def run_benchmarks():
    for scenario in SCENARIOS:
        print(f"=== {scenario['name']} ===")
        agent = SICMAgent()
        for idx, (text, tag, note) in enumerate(scenario["turns"], start=1):
            result = agent.step(text)
            active = [
                f"{k}:{v['label'] or 'active'}"
                for k, v in result["signals"].items()
                if v["active"]
            ]
            print(f"  Turn {idx} [{tag}]: {text}")
            print(f"    Signals: {active} | style={result['style']} | stuck={result['stuck_state']} | meta={result['meta_pattern']}")
            print(f"    Response: {result['response']}")
            print(f"    Note: {note}")
        print(f"  Summary: {agent.timeline.summarize_timeline()}\n")


if __name__ == "__main__":
    run_benchmarks()
