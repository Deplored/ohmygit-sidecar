import subprocess
from pathlib import Path


class Bash:
    def __init__(self, path: Path):
        self.cwd = str(path)

    def repo_exists(self) -> bool:
        return self.evaluate("git rev-parse --is-inside-work-tree")

    def init(self, instructions: list[str]):
        self.run("git init -b main .\n" + "\n".join(instructions))

    def evaluate(self, instruction: str) -> bool:
        try:
            self.run(instruction)
            return True
        except subprocess.CalledProcessError:
            return False

    def run(self, instruction: str):
        subprocess.run(["bash", "-c", instruction], cwd=self.cwd, check=True)
