import os, json, uuid, time
from datetime import datetime
from agents.llm_client import LLMClient
from agents.idea_engine import IdeaEngine
from agents.evaluator import Evaluator
from agents.builder import Builder
from agents.memory import Memory
from agents.meta_learner import MetaLearner

LOG_DIR = "logs"
ARTIFACT_DIR = "artifacts"
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(ARTIFACT_DIR, exist_ok=True)

llm = LLMClient()
memory = Memory()
meta = MetaLearner(memory)
idea_engine = IdeaEngine(llm)
evaluator = Evaluator(llm)
builder = Builder(llm)

def run_idea_build(title: str, context: dict):
    proposals = idea_engine.propose(context).get("ideas", [])
    idea = next((i for i in proposals if i["title"] == title), proposals[0])
    evaluated = evaluator.evaluate_recursive(idea)
    memory.add({"title": idea["title"], "score": evaluated["score"], "accepted": evaluated["accepted"]})
    
    result = {"artifact_id": None, "score": evaluated["score"], "accepted": evaluated["accepted"]}
    if evaluated["accepted"]:
        build_res = builder.build_recursive({"title": idea["title"], "spec": idea["one_liner"]})
        if build_res["artifact"]:
            artifact_id = build_res["artifact"]["id"]
            path = os.path.join(ARTIFACT_DIR, f"{artifact_id}.py")
            with open(path, "w") as f:
                f.write(build_res["artifact"]["code"])
            result["artifact_id"] = artifact_id
        result["logs"] = build_res["logs"]
    
    meta_stats = meta.analyze()
    result["meta"] = meta_stats

    ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    with open(os.path.join(LOG_DIR, f"run_{ts}.json"), "w") as f:
        json.dump([{"idea": idea, "eval": evaluated, "build": result}], f, indent=2)

    return result
