"""Shared helpers: read index.html, style.css and script.js and look inside them."""
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def read(name):
    path = ROOT / name
    if not path.exists():
        pytest.fail(f"{name} is missing")
    return path.read_text(encoding="utf-8", errors="ignore")


class Page(HTMLParser):
    """Collects every tag with its attributes and its text (comments are ignored by the parser)."""
    def __init__(self):
        super().__init__()
        self.elements = []          # dicts: tag, attrs, text
        self.stack = []
        self.doctype = False

    def handle_decl(self, decl):
        if decl.lower().startswith("doctype html"):
            self.doctype = True

    def handle_starttag(self, tag, attrs):
        el = {"tag": tag, "attrs": {k: (v or "") for k, v in attrs}, "text": ""}
        self.elements.append(el)
        if tag not in ("img", "meta", "link", "br", "hr", "input"):
            self.stack.append(el)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        for el in self.stack:
            el["text"] += data

    def all(self, tag):
        return [e for e in self.elements if e["tag"] == tag]


@pytest.fixture(scope="session")
def page():
    p = Page()
    p.feed(read("index.html"))
    return p


def css_rules():
    """Return {selector: declarations} of style.css, comments removed."""
    css = re.sub(r"/\*.*?\*/", "", read("style.css"), flags=re.S)
    rules = {}
    for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        for one in selector.split(","):
            rules[one.strip()] = rules.get(one.strip(), "") + body
    return rules


def js_code():
    js = read("script.js")
    js = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    return re.sub(r"^\s*//.*$", "", js, flags=re.M)
