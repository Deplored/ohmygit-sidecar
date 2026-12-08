import platform
from dataclasses import dataclass
from pathlib import Path

from ohmygit_sidecar import consts, ipc


@dataclass
class PredefinedTool:
    name: str
    path: str
    arguments: str
    discoverable_executable: str = ""

    def discover(self) -> bool:
        if not self.discoverable_executable:
            return False
        try:
            return ipc.evaluate(["where", self.discoverable_executable])
        except FileNotFoundError:
            return ipc.evaluate(["which", self.discoverable_executable])

@dataclass
class HardcodedPathPredefinedTool(PredefinedTool):
    def discover(self) -> bool:
        return Path(self.path).exists()


all = [
    PredefinedTool("Emacs", "emacs", "--chdir .", "emacs"),
    PredefinedTool("Rio", "rio", "", "rio"),
    PredefinedTool("SourceGit", "sourcegit", ".", "sourcegit"),
    PredefinedTool("Visual Studio Code", "code", ".", "code")
]

if platform.system() == "Windows":
    local_appdata = Path.home().joinpath("AppData").joinpath("Local")
    sourcetree_path = str(local_appdata.joinpath("SourceTree").joinpath("SourceTree.exe"))

    all += [
        PredefinedTool("cmd", "start", "cmd"),
        PredefinedTool("PowerShell", "start", "powershell"),
        PredefinedTool("Git for Windows (bash)", "git-bash", "-i", "git-bash"),
        HardcodedPathPredefinedTool("SourceTree", sourcetree_path, f"-f {consts.PROJECT_PATH_TEMPLATE}", sourcetree_path)
    ]

all.sort(key=lambda t: t.name.lower())
