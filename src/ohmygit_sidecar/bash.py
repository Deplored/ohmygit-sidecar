import os
import platform
from pathlib import Path

from ohmygit_sidecar import consts, ipc, saves

bash_executable = saves.bash.read_text(encoding=consts.ENCODING) if saves.bash.exists() else "bash"

def validate_bash_executable():
    global bash_executable
    if (not ipc.available(bash_executable)) and (not Path(bash_executable).exists()):
        if platform.system() == "Windows":
            bash_executable = "bash.exe"
            if not ipc.evaluate(["where", bash_executable]):
                for root, _, files in os.walk(r'C:\Program Files\Git'):
                    if bash_executable in files:
                        bash_executable = os.path.join(root, bash_executable)
                        break
        bash_executable = ""

validate_bash_executable()

def set_bash_executable(new_value: str):
    global bash_executable
    bash_executable = new_value
    saves.bash.write_text(new_value, encoding=consts.ENCODING)
    validate_bash_executable()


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
