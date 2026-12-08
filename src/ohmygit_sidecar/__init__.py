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
    if not bash.bash_executable:
        app.add("Bash not found. Please install it and restart this application.")
        app.run()
        return

    tools_ui = ToolsUI()
    menu = components.Column(
        components.Column(components.Panel("Tools", tools_ui.editor, collapsed=len(tools.data) > 0)),
        components.Spacer(),
    )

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
        menu.add(ui_menu.chapter_panel(chapter, on_level_select))

    app.add(menu)
    app.add(level_ui.ui)
    app.run()
