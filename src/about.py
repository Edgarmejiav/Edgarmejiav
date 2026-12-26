from getdata import DEFAULT_LANG

ABOUT_NAME_FILE = "about"

PLACEHOLDER_MAP = {
    "@ROLE_TAGLINE": "role_tagline",
    "@ABOUT_HEADER": "header",
    "@ABOUT_BIO": "bio",
    "@ABOUT_HIGHLIGHTS": "highlights",
    "@TECH_TITLE": "skill",
    "@TECH_FRONTEND": "tech_frontend",
    "@TECH_BACKEND": "tech_backend",
    "@TECH_DEVOPS": "tech_devops",
    "@PROJECTS_TITLE": "projects_title",
    "@PROJECTS_CONTENT": "projects_content",
    "@EXPERIENCE_TITLE": "exp_title",
    "@EXPERIENCE_SUMMARY": "exp_summary",
    "@EXPERIENCE_CONTENT": "exp_content",
    "@STATS_TITLE": "stats_title",
    "@COLLABORATIONS_TITLE": "collaborations",
    "@COLLABORATIONS_DESC": "colDes",
}


def replace_about(data: dict, lang: str, raw_template: str) -> str:
    about_by_lang = data[ABOUT_NAME_FILE]
    effective_lang = lang or DEFAULT_LANG
    localized = about_by_lang.get(effective_lang, about_by_lang[DEFAULT_LANG])

    rendered = raw_template
    for placeholder, key in PLACEHOLDER_MAP.items():
        rendered = rendered.replace(placeholder, localized.get(key, ""))
    return rendered
