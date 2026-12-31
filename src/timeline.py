from src.signal_field import is_active, get_label


class CognitiveTimeline:
    def __init__(self):
        self.entries = []

    def add(self, text: str, signals: dict):
        self.entries.append({"text": text, "signals": signals})

    def length(self) -> int:
        return len(self.entries)

    def get_all(self):
        return self.entries

    def get_signal_sequence(self, signal_name: str):
        return [is_active(entry["signals"], signal_name) for entry in self.entries]

    def get_label_sequence(self, signal_name: str):
        return [get_label(entry["signals"], signal_name) for entry in self.entries]

    def detect_long_term_patterns(self):
        patterns = []
        if self.get_signal_sequence("curiosity").count(True) >= 5:
            patterns.append("persistent_curiosity")
        if self.get_signal_sequence("affect").count(True) >= 5:
            patterns.append("recurring_affect")
        if self.get_signal_sequence("insight").count(True) >= 3:
            patterns.append("multiple_insights")
        if self.get_signal_sequence("reasoning").count(True) >= 5:
            patterns.append("deepening_reasoning")
        return patterns

    def infer_style(self) -> str:
        if len(self.entries) < 3:
            return "neutral"
        curiosity_count = self.get_signal_sequence("curiosity").count(True)
        reasoning_count = self.get_signal_sequence("reasoning").count(True)
        if curiosity_count > reasoning_count:
            return "nonlinear"
        if reasoning_count > curiosity_count:
            return "linear"
        return "balanced"

    def summarize_timeline(self) -> str:
        patterns = self.detect_long_term_patterns()
        summary = []
        if "persistent_curiosity" in patterns:
            summary.append("You've been exploring ideas consistently.")
        if "recurring_affect" in patterns:
            summary.append("There has been ongoing emotional tension.")
        if "multiple_insights" in patterns:
            summary.append("You've had several realizations along the way.")
        if "deepening_reasoning" in patterns:
            summary.append("Your reasoning has grown more complex over time.")
        if not summary:
            summary.append("Your thinking has been evolving naturally.")
        summary.append(f"Overall session style: {self.infer_style()}.")
        return " ".join(summary)
