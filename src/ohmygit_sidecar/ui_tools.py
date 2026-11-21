import logging
import platform
import subprocess
from dataclasses import dataclass

from bui import components

from ohmygit_sidecar import levels, tools

logger = logging.getLogger(__name__)

@dataclass
class ToolDisplay:
    editor_row: components.Row
    launch_button: components.Button

class ToolsUI:
    def __init__(self):
        self._save_changes_button = components.Button("Save changes", on_click=self._save, enabled=False)

        def create_custom(name):
            create(name)

        def create(name: str, argument: str = "", path: str = ""):
            tool = tools.Tool(name, argument, path)
            tools.data.append(tool)
            self._mark_dirty()
            self._add(tool)

        self.editor = components.Column(
            components.Row(
                components.Popover(
                    "Add new",
                    components.Button("Predefined: cmd", on_click=lambda: create("cmd", "cmd", "start")),
                    components.Button(
                        "Predefined: Git for Windows (bash)",
                        on_click=lambda: create("Git for Windows", "-i", "git-bash"),
                    ),
                    components.Button("Predefined: PowerShell", on_click=lambda: create("PowerShell", "powershell", "start")),
                    components.Button(
                        "Predefined: Rio",
                        on_click=lambda: create("Rio", "", "rio"),
                    ),
                    components.Button(
                        "Predefined: SourceGit",
                        on_click=lambda: create("SourceGit", ".", "sourcegit"),
                    ),
                    components.Button("Predefined: SourceTree", on_click=lambda: create("SourceTree", "-f .", "sourcetree")),
                    components.Button(
                        "Predefined: VS Code",
                        on_click=lambda: create("VS Code", ".", "code"),
                    ),
                    components.TextField("custom", "", on_change=create_custom),
                ),
                self._save_changes_button,
            ),
        )
        self.launcher = components.Row()
        self._displays = {}
        for tool in tools.data:
            self._add(tool)
        self._level: levels.Level|None = None

    def load(self, level: levels.Level):
        self._level = level

    def _mark_dirty(self):
        self._save_changes_button.enabled=True

    def _save(self):
        tools.save()
        self._save_changes_button.enabled = False

    def _add(self, tool: tools.Tool):
        def apply_path(value):
            tool.path = value
            self._mark_dirty()

        def apply_argument(value):
            tool.argument = value
            self._mark_dirty()

        editor_row = components.Row(
            components.Label(tool.name),
            components.TextField("path", tool.path, on_change=apply_path, live=True),
            components.TextField("argument", tool.argument, on_change=apply_argument, live=True),
            components.Button("Remove", on_click=lambda: self._remove(tool))
        )
        self.editor.add(editor_row)
        launch_button = components.Button(f"Open in {tool.name}", on_click=lambda: self._launch(tool))
        self.launcher.add(launch_button)
        self._displays[tool] = ToolDisplay(editor_row, launch_button)

    def _remove(self, tool: tools.Tool):
        display = self._displays.pop(tool)
        self.editor.remove(display.editor_row)
        self.launcher.remove(display.launch_button)
        tools.data.remove(tool)

    def _launch(self, tool: tools.Tool):
        path = str(self._level.saves)
        spec = [tool.path] + tool.argument.split()
        logger.info("Launching %s", spec)
        subprocess.Popen(spec, cwd=path, shell=True)
