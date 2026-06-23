from discount import calculate_discount

def test_case1():
    assert calculate_discount(60000000, 2000000) == 0.1
def test_case2():
    assert calculate_discount(30000000, 2000000) == 0
def test_case3():
    assert calculate_discount(49000000, 2000000) == 0.1