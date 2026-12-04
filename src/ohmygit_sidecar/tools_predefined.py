from dataclasses import dataclass

from ohmygit_sidecar import ipc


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

all = [
    PredefinedTool("cmd", "start", "cmd"),
    PredefinedTool("Emacs", "emacs", "--chdir .", "emacs"),
    PredefinedTool("Git for Windows (bash)", "git-bash", "-i", "git-bash"),
    PredefinedTool("PowerShell", "start", "powershell"),
    PredefinedTool("Rio", "rio", "", "rio"),
    PredefinedTool("SourceGit", "sourcegit", ".", "sourcegit"),
    PredefinedTool("SourceTree", "sourcetree", "-f .", "sourcetree"),
    PredefinedTool("Visual Studio Code", "code", ".", "code"),
    PredefinedTool("Zed", "zeditor", "--classic .", "zeditor")
]
