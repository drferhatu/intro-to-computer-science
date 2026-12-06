"""Part B"""
from conftest import css_rules


def test_stylesheet_is_linked_and_card_used(page):
    """index.html links style.css and has an element with class="card" """
    links = [l for l in page.all("link") if "stylesheet" in l["attrs"].get("rel", "") and l["attrs"].get("href", "").endswith("style.css")]
    assert links, 'connect the stylesheet in the head: <link rel="stylesheet" href="style.css">'
    assert any("card" in e["attrs"].get("class", "").split() for e in page.elements), 'give one element class="card", for example <div class="card">'


def test_three_rules():
    """style.css styles body (background-color, font-family), .card (padding, border) and one more selector"""
    rules = css_rules()
    assert "body" in rules, "write a rule for body"
    assert "background" in rules["body"] and "font-family" in rules["body"], "the body rule needs a background-color and a font-family"
    assert ".card" in rules, "write a rule for .card (with the dot)"
    assert "padding" in rules[".card"] and "border" in rules[".card"], "the .card rule needs padding and a border"
    others = [s for s, body in rules.items() if s not in ("body", ".card") and ":" in body]
    assert others, "write a third rule of your choice, for example for h1"
