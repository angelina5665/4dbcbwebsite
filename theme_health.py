"""Compare live theme references with those in the deployed revision."""
from html.parser import HTMLParser
from urllib.parse import urlsplit


class ThemeAssets(HTMLParser):
    def __init__(self, document):
        super().__init__()
        self.refs = {"theme stylesheet": [], "theme script": []}
        self.feed(document)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            label, key, path = "theme script", "src", "/assets/theme.js"
        elif tag == "link" and "stylesheet" in (attrs.get("rel") or "").lower().split():
            label, key, path = "theme stylesheet", "href", "/assets/theme.css"
        else:
            return
        ref = attrs.get(key) or ""
        if ref.partition("?")[0] == path and urlsplit(ref).path == path:
            self.refs[label].append(ref)


def theme_problems(saved, live):
    expected = ThemeAssets(saved).refs
    actual = ThemeAssets(live).refs
    for label, refs in expected.items():
        if len(refs) != 1:
            yield f"Saved homepage must contain exactly one {label}"
        elif not actual[label]:
            yield f"Live homepage lost its {label}"
        elif actual[label] != refs:
            yield f"Live homepage {label} differs from the saved release or is duplicated"
