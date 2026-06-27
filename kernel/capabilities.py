from dataclasses import dataclass

@dataclass(frozen=True)
class Capability:
    name: str
    description: str
    latency: str
    quality: str

CAPABILITIES = {

    "shell":
        Capability(
            "shell",
            "macOS shell commands",
            "low",
            "medium"
        ),

    "python":
        Capability(
            "python",
            "Python debugging",
            "medium",
            "high"
        ),

    "javascript":
        Capability(
            "javascript",
            "Node/JS debugging",
            "medium",
            "high"
        ),

    "git":
        Capability(
            "git",
            "Git operations",
            "medium",
            "high"
        ),

    "research":
        Capability(
            "research",
            "Long-running research",
            "high",
            "very_high"
        ),

    "doctor":
        Capability(
            "doctor",
            "Architecture and diagnostics",
            "high",
            "very_high"
        )

}
