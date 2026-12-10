#!/usr/bin/env python3
"""Builds the translated home, Support, Privacy and Delete account pages.

The English pages (index.html, support/index.html, privacy/index.html,
delete-account/index.html) are the source. Each piece of
text in them is looked up in i18n/<code>.json (English text -> translation, with its links
and bold kept) and the result is written to <code>/ and its support/, privacy/ and delete-account/. A missing
or unused translation, or one whose tags differ from the English, stops the build, so no
page is left half translated. It also refreshes the language menu and the alternate links
in the English pages.

Run `python3 build.py` after editing an English page or a translation.
`python3 build.py --list` prints the English texts in order.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://wz333.app/whatcha"
# Each page's folder; the home page's is the top one.
PAGES = ["support/", "privacy/", "delete-account/", ""]
LANGUAGES = {
    "en": "English",
    "zh-Hans": "简体中文",
    "zh-Hant": "繁體中文",
    "ja": "日本語",
    "es": "Español",
    "ko": "한국어",
}
# What a screen reader calls the language menu.
MENU = {"en": "Language", "zh-Hans": "语言", "zh-Hant": "語言", "ja": "言語", "es": "Idioma", "ko": "언어"}

# The texts: a description, or the inside of an element that holds only text, links and bold.
TEXT = re.compile(
    r'(?P<open><meta name="description" content=")(?P<meta>[^"]*)(?=")'
    r'|(?P<tag><(?P<name>title|h1|h2|h3|p|li|summary)(?: [^>]*)?>)(?P<body>.*?)(?=</(?P=name)>)'
    r'|(?P<link><a (?:class="slab" )?href="[^"]*"(?: aria-current="page")?>)(?P<label>[^<]*)(?=</a>)'
    r'|(?P<aria><nav class="nav" aria-label=")(?P<nav>[^"]*)(?=")'
)
# The same in every language.
SAME = {"whatcha.support@gmail.com"}


def pieces(match):
    for before, text in (("open", "meta"), ("tag", "body"), ("link", "label"), ("aria", "nav")):
        if match[before] is not None:
            return match[before], match[text]


def tags(text):
    return sorted(re.findall(r"<[^>]+>", text))


def bare(page):
    """The page without what this script adds to it."""
    page = re.sub(r'  <link rel="(?:alternate|canonical)"[^>]*>\n', "", page)
    page = re.sub(r'  <script src="[^"]*lang\.js"></script>\n', "", page)
    return re.sub(r' *<select class="language".*?</select>\n', "", page, flags=re.S)


def address(code, name):
    return f"{SITE}/{name}" if code == "en" else f"{SITE}/{code}/{name}"


def finish(page, code, name):
    up = "../" * (name.count("/") + (code != "en"))
    head = f'  <link rel="canonical" href="{address(code, name)}">\n'
    for other in LANGUAGES:
        head += f'  <link rel="alternate" hreflang="{other}" href="{address(other, name)}">\n'
    head += f'  <link rel="alternate" hreflang="x-default" href="{address("en", name)}">\n'
    head += f'  <script src="{up}lang.js"></script>\n'
    page = page.replace("</head>", head + "</head>", 1)
    menu = f'      <select class="language" aria-label="{MENU[code]}">\n'
    for other, title in LANGUAGES.items():
        path = (f"{up}{name}" if other == "en" else f"{up}{other}/{name}") or "./"
        chosen = " selected" if other == code else ""
        menu += f'        <option value="{path}" lang="{other}"{chosen}>{title}</option>\n'
    menu += "      </select>\n"
    return page.replace("    </nav>\n", menu + "    </nav>\n", 1)


def main():
    sources = {name: bare((ROOT / name / "index.html").read_text()) for name in PAGES}
    texts = []
    for page in sources.values():
        for match in TEXT.finditer(page):
            text = pieces(match)[1]
            if text not in SAME and text not in texts:
                texts.append(text)
    if "--list" in sys.argv:
        print("\n".join(texts))
        return

    problems, built = [], {}
    for code in LANGUAGES:
        words = {}
        if code != "en":
            words = json.loads((ROOT / "i18n" / f"{code}.json").read_text())
            problems += [f"{code}: not translated: {t}" for t in texts if not words.get(t)]
            problems += [f"{code}: no longer in the pages: {t}" for t in words if t not in texts]
            problems += [f"{code}: different tags: {t}" for t in texts if t in words and tags(t) != tags(words[t])]
        for name, page in sources.items():
            if code == "en":
                built[ROOT / name / "index.html"] = finish(page, code, name)
                continue

            def translate(match):
                before, text = pieces(match)
                return before + words.get(text, text)

            page = TEXT.sub(translate, page)
            page = page.replace('<html lang="en">', f'<html lang="{code}">')
            # One folder deeper than the shared files; the pages link to each other as they did.
            page = re.sub(r'(src|href)="((?:\.\./)*)(img/|sky\.js|style\.css)', r'\1="../\2\3', page)
            built[ROOT / code / name / "index.html"] = finish(page, code, name)
    if problems:
        sys.exit("\n".join(problems))
    for path, page in built.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page)
    print(f"{len(texts)} texts, {len(built)} pages")


main()
