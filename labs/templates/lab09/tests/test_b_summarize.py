"""Part B"""
from conftest import check


def test_q3():
    """q3.sql: one row with the number of orders and the average delivery time rounded to 1 decimal"""
    check("q3.sql", [(16, 28.9)])


def test_q4():
    """q4.sql: the number of orders of each customer, most orders first, ties in alphabetical order"""
    check("q4.sql", [("Ada", 5), ("Bora", 4), ("Elif", 3), ("Cem", 2), ("Deniz", 2)])
