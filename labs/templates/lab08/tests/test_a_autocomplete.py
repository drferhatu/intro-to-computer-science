"""Part A"""
from conftest import run


def answer(start):
    out = run("autocomplete.py", start + "\n")
    return out.replace("Start: ", "", 1).strip()


def test_autocomplete_we():
    """autocomplete.py: 'we' continues as 'we talk about the lab .'"""
    assert answer("we") == "we talk about the lab .", f"got {answer('we')!r}"


def test_autocomplete_most_frequent_and_case():
    """autocomplete.py picks the most frequent follower ('then' → 'then i drink tea and i') and lowercases the input"""
    assert answer("then") == "then i drink tea and i", f"got {answer('then')!r}"
    assert answer("AFTER") == "after the lab . the lab", f"'AFTER' should work like 'after'; got {answer('AFTER')!r}"


def test_autocomplete_stops():
    """autocomplete.py stops when a word has no follower: 'until' → 'until tomorrow', 'zebra' → 'zebra'"""
    assert answer("until") == "until tomorrow", f"got {answer('until')!r}"
    assert answer("zebra") == "zebra", f"a word that is not in the text should be printed alone; got {answer('zebra')!r}"
