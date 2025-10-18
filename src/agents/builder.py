import uuid, tempfile, docker, time, os
from .llm_client import LLMClient

class Builder:
    def __init__(self, llm: LLMClient, max_iters=6):
        self.llm = llm
        self.max_iters = max_iters
        self.docker_client = docker.from_env()

    def generate_code(self, spec):
        prompt = f"Generate a Python micro-service: {spec}"
        return self.llm.generate(prompt)

    def run_tests_in_sandbox(self, code):
        tmpdir = tempfile.mkdtemp()
        fname = os.path.join(tmpdir, "app.py")
        with open(fname, "w") as f: f.write(code)
        try:
            result = self.docker_client.containers.run(
                "python:3.11-slim",
                f"python /tmp/app.py",
                volumes={tmpdir: {'bind': '/tmp', 'mode': 'rw'}},
                remove=True
            )
            return True, result.decode()
        except Exception as e:
            return False, str(e)

    def build_recursive(self, spec):
        iters, test_ok, artifact, logs = 0, False, None, []
        while not test_ok and iters < self.max_iters:
            code = self.generate_code(spec)
            ok, out = self.run_tests_in_sandbox(code)
            logs.append({"iter": iters, "ok": ok, "out": out[:200]})
            if ok:
                artifact = {"id": str(uuid.uuid4()), "code": code}
                test_ok = True
                break
            spec["feedback"] = out[:200]
            iters += 1
            time.sleep(0.1)
        return {"artifact": artifact, "success": test_ok, "logs": logs}
