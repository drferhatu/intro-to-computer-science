"""Part A"""


def test_title_and_heading(page):
    """index.html has a real <title> and exactly one <h1> with text"""
    titles = page.all("title")
    assert titles and titles[0]["text"].strip() not in ("", "TODO"), "replace TODO in <title> with the title of your page"
    h1 = page.all("h1")
    assert len(h1) == 1, f"the page needs exactly one <h1>, found {len(h1)}"
    assert h1[0]["text"].strip(), "the <h1> is empty: write your name in it"


def test_paragraph_and_image(page):
    """index.html has a paragraph with text and an image with src and alt"""
    assert any(p["text"].strip() for p in page.all("p") if p["attrs"].get("id") != "message"), "add a <p> that says something about you"
    images = page.all("img")
    assert images, "add an <img> (photo.svg is in the folder)"
    assert images[0]["attrs"].get("src", "").strip(), "the <img> needs a src: which file should it show?"
    assert images[0]["attrs"].get("alt", "").strip(), "the <img> needs an alt text: describe the picture in a few words"


def test_list_and_link(page):
    """index.html has a list with at least three items and a link whose href starts with http"""
    assert page.all("ul") or page.all("ol"), "add a list: <ul> or <ol>"
    items = [li for li in page.all("li") if li["text"].strip()]
    assert len(items) >= 3, f"the list needs at least three <li> items with text, found {len(items)}"
    links = [a for a in page.all("a") if a["attrs"].get("href", "").startswith("http")]
    assert links and links[0]["text"].strip(), "add a link: <a href=\"https://...\">some text</a>"
