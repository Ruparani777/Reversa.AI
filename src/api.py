from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from orchestrator import run_idea_build
import os

app = FastAPI(title="Prodigy.AI SaaS API")

class IdeaRequest(BaseModel):
    title: str
    context: dict

@app.post("/submit_idea")
def submit_idea(req: IdeaRequest):
    try:
        result = run_idea_build(req.title, req.context)
        return {"success": True, **result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/get_artifact/{artifact_id}")
def get_artifact(artifact_id: str):
    path = f"art

ifacts/{artifact_id}.py"
 if not os.path.exists(path):
 raise HTTPException(status_code=404, detail="Artifact not found")
 with open(path, "r") as f:
 return {"artifact_code": f.read()}
if name == "main":
 import uvicorn
 uvicorn.run(app, host="0.0.0.0", port=8000)
