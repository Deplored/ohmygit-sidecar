import logging

from bui import components

from ohmygit_sidecar import levels
from ohmygit_sidecar.ui_menu import chapter_panel
from ohmygit_sidecar.ui_level import LevelUI
from ohmygit_sidecar.ui_glue import Glue

logging.basicConfig()


def main() -> None:
    glue = Glue()
    glue.tabs = components.Tabs([
        ("Menu", components.Column(*[chapter_panel(chapter, glue) for chapter in levels.chapters])),
        ("Level", glue.level.ui()),
    ], enabled=False)
    app = components.App(
        "Oh My Git! Sidecar",
        (640, 480),
        glue.tabs
    )
    app.run()
