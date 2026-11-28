"""Part A"""
from conftest import check


def test_q1():
    """q1.sql: the three restaurants rated 4.5 or more, best first"""
    check("q1.sql", [("Lahmacun 23", 4.8), ("Harput Sofrası", 4.7), ("Sushi Mavi", 4.5)])


def test_q2():
    """q2.sql: the three most expensive orders, most expensive first"""
    check("q2.sql", [("Deniz", 720), ("Ada", 640), ("Deniz", 510)])
