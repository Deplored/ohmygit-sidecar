import logging

from bui import components

from ohmygit_sidecar import levels, ui_menu
from ohmygit_sidecar.ui_level import LevelUI

logging.basicConfig()


def main() -> None:
    app = components.App(
        "Oh My Git! Sidecar",
        (640, 480),
    )
    menu = components.Column()

    def show_menu(level: levels.Level):
        ui_menu.refresh(level)
        menu.visible = True

    level_ui = LevelUI(show_menu)

    def on_level_select(level: levels.Level):
        level.load()
        level_ui.load(level)
        menu.visible = False

    for chapter in levels.chapters:
        menu.add(ui_menu.chapter_panel(chapter, on_level_select))

    app.add(menu)
    app.add(level_ui.ui)
    app.run()
