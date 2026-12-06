"""Part C"""
import re

from conftest import js_code


def test_button_message_and_script(page):
    """index.html has a button with id="hello", a paragraph with id="message", and loads script.js"""
    assert any(b["attrs"].get("id") == "hello" for b in page.all("button")), 'add <button id="hello">...</button>'
    assert any(e["attrs"].get("id") == "message" for e in page.elements), 'add an empty paragraph: <p id="message"></p>'
    assert any(s["attrs"].get("src", "").endswith("script.js") for s in page.all("script")), 'load the script at the end of the body: <script src="script.js"></script>'


def test_script_finds_listens_changes():
    """script.js finds the two elements, listens for a click, and changes the text of the message"""
    js = js_code()
    assert re.search(r"(querySelector|getElementById)\s*\(\s*[\"'`]#?hello[\"'`]", js), 'find the button: document.querySelector("#hello")'
    assert re.search(r"(querySelector|getElementById)\s*\(\s*[\"'`]#?message[\"'`]", js), 'find the paragraph: document.querySelector("#message")'
    assert re.search(r"addEventListener\s*\(\s*[\"'`]click[\"'`]|\.onclick\s*=", js), 'listen for the click: button.addEventListener("click", function () { ... })'
    assert re.search(r"\.(textContent|innerText|innerHTML)\s*\+?=", js), "change the page: message.textContent = \"...\""
