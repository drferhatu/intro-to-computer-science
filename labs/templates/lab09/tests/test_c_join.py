"""Part C"""
from conftest import check


def test_q5():
    """q5.sql: customer, restaurant name and total of every order of 400 TL or more, most expensive first"""
    check("q5.sql", [("Deniz", "Sushi Mavi", 720), ("Ada", "Sushi Mavi", 640), ("Deniz", "Harput Sofrası", 510),
                     ("Elif", "Harput Sofrası", 455), ("Ada", "Harput Sofrası", 420)])
