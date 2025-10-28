from pathlib import Path


def get_root_path() -> Path:
    return Path(__file__).parent.parent.parent


def get_app_path() -> Path:
    return get_root_path() / "ByItsuki-navigateur"


def get_navigation_data_path() -> Path:
    return get_app_path() / "configuration" / "data_navigation"
