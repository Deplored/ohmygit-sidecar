import subprocess
from pathlib import Path


class Bash:
    def __init__(self, path: Path):
        self.cwd = str(path)

    def repo_exists(self) -> bool:
        try:
            self._run("git rev-parse --is-inside-work-tree")
            return True
        except subprocess.CalledProcessError:
            return False

    def init(self, instructions: list[str]):
        self._run("git init -b main .\n" + '\n'.join(instructions))

    def _run(self, instruction: str):
        subprocess.run(["bash", "-c", instruction], cwd=self.cwd, check=True)
