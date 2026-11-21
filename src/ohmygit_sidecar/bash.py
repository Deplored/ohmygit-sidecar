from pathlib import Path

from ohmygit_sidecar import ipc


def _get_bash_command(instruction: str) -> list[str]:
    return ["bash", "-c", instruction]

class Bash:
    def __init__(self, path: Path):
        self.cwd = str(path)

    def repo_exists(self) -> bool:
        return self.evaluate("git rev-parse --is-inside-work-tree")

    def init(self, instructions: list[str]):
        self.run("git init -b main .\n" + "\n".join(instructions))

    def evaluate(self, instruction: str) -> bool:
        return ipc.evaluate(_get_bash_command(instruction), self.cwd)

    def run(self, instruction: str):
        ipc.run(_get_bash_command(instruction), self.cwd)
