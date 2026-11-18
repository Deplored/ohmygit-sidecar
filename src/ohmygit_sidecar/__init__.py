import logging

from bui import components

from ohmygit_sidecar import levels

logging.basicConfig()


def main() -> None:
    app = components.App(
        "Oh My Git! Sidecar",
        (640, 480),
    )
    for chapter in levels.chapters:
        app.add(
            components.Panel(
                chapter.name,
                *[components.Label(level.title) for level in chapter.levels],
                collapsed=True,
            )
        )
    app.run()
