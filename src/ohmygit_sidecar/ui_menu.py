import os
import shutil
import stat
from collections.abc import Callable

from bui import components

from ohmygit_sidecar import levels, stats


class LevelRow:
    def __init__(self, level: levels.Level, on_select: Callable[[levels.Level], None]):
        self._level = level
        self._title_label = components.Label("")
        self._clear_progress_button = components.Button(
            "Reset", on_click=self._clear_progress, weight=0.5
        )
        self.ui = components.Row(
            components.Button(level.title, on_click=lambda: on_select(level), weight=3),
            self._title_label,
            self._clear_progress_button,
        )
        self.refresh()

    def refresh(self):
        saves_exist = self._level.saves.exists()
        self._clear_progress_button.enabled = saves_exist
        self._title_label.text = "Completed" if self._level.name in stats.completed_levels else "Started" if saves_exist else "Not started"

    def _clear_progress(self):
        def remove_readonly(func, path, _):
            os.chmod(path, stat.S_IWRITE)
            func(path)

        shutil.rmtree(self._level.saves, onexc=remove_readonly)
        self.refresh()


_level_rows: dict[levels.Level, LevelRow] = {}


def refresh(level: levels.Level):
    _level_rows[level].refresh()


def _level_row(
    level: levels.Level, on_select=Callable[[levels.Level], None]
) -> components.Row:
    level_row = LevelRow(level, on_select)
    _level_rows[level] = level_row
    return level_row.ui


def chapter_panel(
    chapter: levels.Chapter, on_select=Callable[[levels.Level], None]
) -> components.Component:
    rows = [_level_row(level, on_select) for level in chapter.levels]
    if chapter.name == "sandbox":
        return components.Box(components.Label(chapter.name, bold=True), *rows)

    return components.Panel(
        chapter.name,
        *rows,
        collapsed=chapter.name != stats.last_chapter,
    )
