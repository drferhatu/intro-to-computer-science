"""Part B"""
from conftest import run, after_prompts


def size(height, weight):
    return after_prompts(run("size.py", f"{height}\n{weight}\n"))


def test_distance():
    """size.py: distance(170, 65, 180, 70) is 15, and the order of the two people does not matter"""
    from size import distance
    assert distance(170, 65, 180, 70) == 15, f"got {distance(170, 65, 180, 70)}"
    assert distance(180, 70, 170, 65) == 15, "distance must not be negative: use abs()"
    assert distance(160, 54, 160, 54) == 0


def test_size_three_people():
    """size.py: 160 cm 52 kg → S, 171 cm 67 kg → M, 186 cm 92 kg → L"""
    assert size(160, 52) == "S", f"160/52: got {size(160, 52)!r}"
    assert size(171, 67) == "M", f"171/67: got {size(171, 67)!r}"
    assert size(186, 92) == "L", f"186/92: got {size(186, 92)!r}"


def test_size_borderline_and_tie():
    """size.py: 166 cm 61 kg → M (nearest customer is 168/63); on a tie (176/77) the first customer in the file wins → M"""
    assert size(166, 61) == "M", f"166/61: got {size(166, 61)!r}"
    assert size(176, 77) == "M", f"176/77 is equally near to an M and an L customer; the M comes first in the file. Got {size(176, 77)!r}"


def test_size_output_format():
    """size.py prompts 'Height (cm): ' and 'Weight (kg): ' and prints 'Size: S'"""
    out = run("size.py", "158\n50\n")
    assert "Height (cm): " in out and "Weight (kg): " in out, f"prompts missing: {out!r}"
    assert out.strip().endswith("Size: S"), f"got {out!r}"
