from pathlib import Path

from platformdirs import PlatformDirs

dirs = PlatformDirs("omgsidecar", "Frozen District")

def savepath(level: Path) -> Path:
    return Path(dirs.user_data_dir).joinpath(level)

stats = Path(dirs.user_data_dir).joinpath('stats')
tools = Path(dirs.user_data_dir).joinpath('tools')
