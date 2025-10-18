from .memory import Memory

class MetaLearner:
    def __init__(self, memory: Memory):
        self.memory = memory

    def analyze(self):
        scores = [r["score"] for r in self.memory.data if "score" in r]
        threshold = 0.7
        if scores:
            avg_score = sum(scores) / len(scores)
            threshold = min(0.95, avg_score + 0.05)
        return {"suggested_score_threshold": threshold, "avg_score": sum(scores)/len(scores) if scores else None}
