import json

from ohmygit_sidecar import consts, saves

completed_levels: list[str] = []
last_chapter: str = ""

_COMPLETED_LEVELS = "completed_levels"
_LAST_CHAPTER = "last_chapter"


if saves.stats.exists():
    data = json.loads(saves.stats.read_text(encoding=consts.ENCODING))
    completed_levels = data.get(_COMPLETED_LEVELS, [])
    last_chapter = data.get(_LAST_CHAPTER, "")

def save():
    saves.stats.write_text(json.dumps({_COMPLETED_LEVELS: completed_levels, _LAST_CHAPTER: last_chapter}), encoding=consts.ENCODING)

def level_opened(chapter_name: str):
    global last_chapter
    last_chapter = chapter_name
    save()

def level_completed(name: str):
    if name not in completed_levels:
        completed_levels.append(name)
        save()
