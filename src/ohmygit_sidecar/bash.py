import os
from pathlib import Path

from ohmygit_sidecar import ipc


def _get_bash_command(instruction: str) -> list[str]:
    return ["bash", "-c", instruction]

class Bash:
    def __init__(self, path: Path, gitconfig: Path):
        self.cwd = str(path)
        self.env = os.environ.copy()
        self.env['GIT_CONFIG_GLOBAL'] = str(gitconfig)

    def repo_exists(self) -> bool:
        return self.evaluate("git rev-parse --is-inside-work-tree")

    def evaluate(self, instruction: str) -> bool:
        return ipc.evaluate(_get_bash_command(instruction), self.cwd, self.env)

    def run(self, instruction: str):
        ipc.run(_get_bash_command(instruction), self.cwd, self.env)
