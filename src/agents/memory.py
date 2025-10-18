from typing import List, Dict
import uuid

class Memory:
    def __init__(self):
        self.data: List[Dict] = []

    def add(self, record: Dict):
        record["id"] = str(uuid.uuid4())
        self.data.append(record)

    def query(self, text: str, top_k=3):
        return sorted(self.data, key=lambda x: text in x.get("text",""), reverse=True)[:top_k]
