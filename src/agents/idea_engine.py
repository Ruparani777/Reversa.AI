from .llm_client import LLMClient

class IdeaEngine:
    def __init__(self, llm: LLMClient):
        self.llm = llm

    def propose(self, context: dict):
        prompt = f"Generate 5 unique AI micro-product ideas for context: {context}"
        response = self.llm.generate(prompt)
        ideas = [{"title": f"Idea {i}", "one_liner": line[:120]} for i,line in enumerate(response.splitlines()[:5])]
        return {"ideas": ideas}
