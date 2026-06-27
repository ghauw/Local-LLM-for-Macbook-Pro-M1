from kernel.config import cfg

class ModelRegistry:
    def __init__(self):
        self.models = cfg.load("models")

    def default(self, task: str) -> str:
        return self.models["default"].get(task, self.models["default"]["shell"])

    def reasoning(self, depth="short") -> str:
        return self.models["reasoning"][depth]

    def limit(self, task: str) -> int:
        return self.models["limits"].get(f"{task}_tokens", 256)

    def keep_alive(self, model: str) -> str:
        return self.models["keep_alive"].get(model, "5m")

registry = ModelRegistry()
