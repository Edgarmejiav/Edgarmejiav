# Inspired by https://github.com/SergioRibera/
from pathlib import Path

from about import replace_about
from getdata import BASE_DIR, DEFAULT_LANG, get_all_by_lang, replace_lang

TEMPLATE_README = BASE_DIR / "template.md"
BASIC_NAME = "README"
LANGS = ["", "EN", "ES"]


def main() -> None:
    data = get_all_by_lang()
    raw_template_content = TEMPLATE_README.read_text(encoding="utf-8")

    for lang in LANGS:
        effective_lang = lang or DEFAULT_LANG
        rendered = replace_lang(raw_template_content, lang, LANGS)
        rendered = replace_about(data, lang, rendered)
        rendered = rendered.replace("@LANG", effective_lang)

        suffix = f"_{lang.upper()}" if lang else ""
        out_path = BASE_DIR / f"{BASIC_NAME}{suffix}.md"
        out_path.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
