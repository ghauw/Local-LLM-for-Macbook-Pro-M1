from kernel.models import registry
from kernel.plans import ExecutionPlan

class Router:
    def classify(self, mode: str, text: str) -> str:
        t = text.lower()

        if mode in {"sh", "shell"}:
            return "shell"
        if mode in {"py", "python"}:
            return "python"
        if mode in {"js", "javascript"}:
            return "javascript"
        if mode in {"reason", "research", "doctor", "git"}:
            return mode

        if any(x in t for x in ["traceback", "venv", "pip", "python", "module not found"]):
            return "python"
        if any(x in t for x in ["npm", "node", "package.json", "javascript"]):
            return "javascript"
        if any(x in t for x in ["git", "commit", "push", "branch", "remote"]):
            return "git"
        if any(x in t for x in ["research", "news", "browse", "source", "citation"]):
            return "research"
        return "shell"

    def route(self, mode: str, text: str) -> ExecutionPlan:
        task = self.classify(mode, text)

        hard = any(x in text.lower() for x in [
            "traceback", "stack trace", "architecture", "design", "debug",
            "why", "explain", "refactor", "repo", "multi-step",
            "permission denied", "not found", "error"
        ])

        if task == "research":
            model = registry.default("research")
            reason = "research task"
        elif task == "doctor":
            model = registry.default("doctor")
            reason = "doctor task"
        elif hard:
            model = "mac-medium"
            reason = "hard/debug task"
        else:
            model = registry.default(task)
            reason = f"default {task}"

        return ExecutionPlan(
            capability=task,
            model=model,
            max_tokens=registry.limit(task),
            keep_alive=registry.keep_alive(model),
            latency_target_s=2.0 if task == "shell" else 8.0,
            quality="medium" if task == "shell" else "high",
            reason=reason,
        )

router = Router()
