import random, time
from .llm_client import LLMClient

class Evaluator:
    def __init__(self, llm: LLMClient, threshold=0.7, max_iters=4):
        self.llm = llm
        self.threshold = threshold
        self.max_iters = max_iters

    def score(self, idea):
        return random.uniform(0.3, 0.9)

    def refine(self, idea):
        idea["one_liner"] += " (refined)"
        return idea

    def evaluate_recursive(self, idea):
        iters, score = 0, self.score(idea)
        history = []
        while score < self.threshold and iters < self.max_iters:
            idea = self.refine(idea)
            score = self.score(idea)
            history.append((iters, score))
            iters += 1
            time.sleep(0.1)
        idea["score"] = score
        idea["eval_history"] = history
        idea["accepted"] = score >= self.threshold
        return idea
