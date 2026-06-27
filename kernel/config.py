from pathlib import Path
import yaml

ROOT = Path.home() / ".local-ai"
CONFIG = ROOT / "config"

class Config:
    def __init__(self):
        self._cache = {}

    def load(self, name):
        if name not in self._cache:
            with open(CONFIG / f"{name}.yaml", "r") as f:
                self._cache[name] = yaml.safe_load(f)
        return self._cache[name]

cfg = Config()
