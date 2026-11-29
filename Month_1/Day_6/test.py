import pytest
from func import apply_discount


# 1. Normal cases test karna
def test_valid_discount():
    assert apply_discount(1000, 10) == 900
    assert apply_discount(500, 50) == 250


# 2. Edge / corner cases test karna (0% aur 100% discount)
def test_edge_cases():
    assert apply_discount(200, 0) == 200
    assert apply_discount(200, 100) == 0


# 3. Galat input par error (exception) test karna
def test_invalid_inputs():
    with pytest.raises(ValueError):
        apply_discount(-100, 10)
    with pytest.raises(ValueError):
        apply_discount(100, 150)