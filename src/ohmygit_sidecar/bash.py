import os
import platform
from pathlib import Path

from ohmygit_sidecar import ipc

bash_executable = "bash"

if platform.system() == "Windows":
    bash_exe = "bash.exe"
    if not ipc.evaluate(["where", bash_executable]):
        bash_executable = ""
        for root, _, files in os.walk(r'C:\Program Files\Git'):
            if bash_exe in files:
                bash_executable = os.path.join(root, bash_exe)
                break
elif not ipc.available(bash_executable):
    bash_executable = ""


def _get_bash_command(instruction: str) -> list[str]:
    return [bash_executable, "-c", instruction]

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
