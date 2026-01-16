from convert import km_to_miles, miles_to_km
def test_km_to_miles():
    assert round(km_to_miles(10), 2) == 6.21
def test_miles_to_km():
    assert round(miles_to_km(6.21), 2) == 9.99
def test_zero():
    assert km_to_miles(0) == 0
    assert miles_to_km(0) == 0