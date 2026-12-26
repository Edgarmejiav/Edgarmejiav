import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
REPO_URL = "https://github.com/Edgarmejiav/Edgarmejiav/blob/main"
DEFAULT_LANG = "EN"

LANG_LABELS = {
    "EN": "English",
    "ES": "Español",
}

LANG_FILES = {
    "EN": "README.md",
    "ES": "README_ES.md",
}


def replace_lang(raw: str, current_lang: str, langs: list[str]) -> str:
    effective_lang = current_lang or DEFAULT_LANG
    links = []
    for code in langs:
        if not code:
            continue
        label = LANG_LABELS.get(code, code)
        if code == effective_lang:
            links.append(f"<strong>{label}</strong>")
        else:
            target_file = LANG_FILES.get(code, f"README_{code}.md")
            links.append(f'<a href="{REPO_URL}/{target_file}">{label}</a>')
    return raw.replace("@LANGUAGES", "&nbsp;|&nbsp;".join(links))


def load_json_file(name: str, lang: str = "") -> dict | list:
    suffix = f".{lang}" if lang else ""
    file_path = DATA_DIR / f"{name}{suffix}.json"
    with file_path.open("r", encoding="utf-8") as json_file:
        return json.load(json_file)


def get_all_files() -> list[tuple[str, str]]:
    files: list[tuple[str, str]] = []
    for path in sorted(DATA_DIR.iterdir()):
        if path.is_file() and path.suffix == ".json":
            parts = path.name.split(".")
            name = parts[0]
            lang = parts[1] if len(parts) == 3 else ""
            files.append((name, lang))
    return files


def get_all_by_lang() -> dict:
    data: dict = {}
    for name, lang in get_all_files():
        content = load_json_file(name, lang)
        if not lang:
            data[name] = content
        else:
            data.setdefault(name, {})[lang] = content
    return data