from bui import components

from ohmygit_sidecar import levels
from ohmygit_sidecar.ui_glue import Glue

def level_row(level: levels.Level, glue: Glue) -> components.Row:
    return components.Row(
        components.Button(level.title, on_click=lambda: glue.open(level), weight=3),
        components.Label("Started" if level.saves.exists() else "Not started")
    )

def chapter_panel(chapter: levels.Chapter, glue: Glue) -> components.Panel:
    return components.Panel(
        chapter.name,
        *[level_row(level, glue) for level in chapter.levels],
        collapsed=True
    )
