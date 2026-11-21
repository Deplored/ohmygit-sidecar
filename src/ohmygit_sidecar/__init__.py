from bui import components

from ohmygit_sidecar import debug, levels, tools, ui_menu
from ohmygit_sidecar.ui_level import LevelUI
from ohmygit_sidecar.ui_tools import ToolsUI


def main() -> None:
    debug.init()
    app = components.App(
        "Oh My Git! Sidecar",
        (640, 480),
    )
    tools_ui = ToolsUI()
    menu = components.Column(
        components.Column(
            components.Panel("Tools", tools_ui.editor, collapsed=len(tools.data) > 0),
            components.Panel("Preferences", components.Checkbox("Verbose logging", False, on_change=debug.apply_verbose_logging), collapsed=True),
        ),
        components.Spacer(),
    )

    def show_menu(level: levels.Level):
        ui_menu.refresh(level)
        menu.visible = True

    level_ui = LevelUI(tools_ui.launcher, show_menu)

    def on_level_select(level: levels.Level):
        level.load()
        level_ui.load(level)
        tools_ui.load(level)
        menu.visible = False

    for chapter in levels.chapters:
        menu.add(ui_menu.chapter_panel(chapter, on_level_select))

    app.add(menu)
    app.add(level_ui.ui)
    app.run()
