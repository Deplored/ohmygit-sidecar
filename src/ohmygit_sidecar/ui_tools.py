from dataclasses import dataclass

from bui import components

from ohmygit_sidecar import bash, consts, ipc, levels, tools, tools_predefined


@dataclass
class ToolDisplay:
    editor_row: components.Row
    launch_button: components.Button

class ToolsUI:
    def __init__(self):
        self._save_changes_button = components.Button("Save changes", on_click=self._save, enabled=False)
        self.on_bash_changed = lambda: None

        def button(p: tools_predefined.PredefinedTool):
            return components.Button(p.name, on_click=lambda: self._create_tool(p.name, p.path, p.arguments))

        def set_bash_executable(path: str):
            bash.set_bash_executable(path)
            self.on_bash_changed()

        self.editor = components.Column(
            components.TextField(label="Bash executable", value=bash.bash_executable, on_change=set_bash_executable),
            components.Row(
                components.Popover(
                    "Add new",
                    *[button(p) for p in tools_predefined.all],
                    components.TextField("custom", "", on_change=self._create_tool),
                    components.Label("GitHub Desktop doesn't support automatic launching.\nCopy path or open folder and add it to GitHub Desktop manually.")
                ),
                components.Button("Autodiscover", on_click=self._autodiscover),
                self._save_changes_button,
            )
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

    def _autodiscover(self):
        def _already_added(tool_name: str):
            for added in tools.data:
                if added.name == tool_name:
                    return True
            return False

        for predefined in tools.tools_predefined.all:
            if _already_added(predefined.name):
                continue
            if predefined.discover():
                self._create_tool(predefined.name, predefined.path, predefined.arguments)

    def _create_tool(self, name: str, path: str = "", argument: str = ""):
        tool = tools.Tool(name, path, argument)
        tools.data.append(tool)
        self._mark_dirty()
        self._add(tool)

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
        self._mark_dirty()

    def _launch(self, tool: tools.Tool):
        project_path = str(self._level.main_repo.path)

        def expand(part: str) -> str:
            if part == consts.PROJECT_PATH_TEMPLATE:
                return project_path
            return part

        spec = [tool.path] + [expand(part) for part in tool.argument.split()]
        ipc.launch(spec, cwd=project_path)
