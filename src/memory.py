class Memory:
    def __init__(self):
        self.history = []

    def add(self, text: str, signals: dict):
        self.history.append({"text": text, "signals": signals})

    def last(self):
        return self.history[-1] if self.history else None

    def recent_signals(self, n: int = 5):
        return [entry["signals"] for entry in self.history[-n:]]
