from bui import components

from ohmygit_sidecar import bash, debug, levels, stats, tools, ui_menu
from ohmygit_sidecar.ui_level import LevelUI
from ohmygit_sidecar.ui_tools import ToolsUI


def main() -> None:
    debug.init()
    app = components.App(
        "Oh My Git! Sidecar",
        (960, 640),
    )

    tools_ui = ToolsUI()
    bash_not_found_warning = components.Label("Bash not found. Please install it or specify the path in Tools. Restart this application afterwards.")
    levels_container = components.Column()
    menu = components.Column(
        components.Column(components.Panel("Tools", tools_ui.editor, collapsed=len(tools.data) > 0)),
        components.Spacer(),
        levels_container
    )

    def refresh_bash():
        valid = bool(bash.bash_executable)
        levels_container.visible = valid
        bash_not_found_warning.visible = not valid

    refresh_bash()
    tools_ui.on_bash_changed = refresh_bash

    app.add(bash_not_found_warning)

    app.add(menu)

    def show_menu(level: levels.Level):
        ui_menu.refresh(level)
        menu.visible = True

    level_ui = LevelUI(tools_ui.launcher, show_menu)

    def on_level_select(level: levels.Level):
        stats.level_opened(chapter_name=level.chapter_name)
        level.load()
        level_ui.load(level)
        tools_ui.load(level)
        menu.visible = False

    for chapter in levels.chapters:
        levels_container.add(ui_menu.chapter_panel(chapter, on_level_select))

    app.add(level_ui.ui)

    app.add()
    app.run()
