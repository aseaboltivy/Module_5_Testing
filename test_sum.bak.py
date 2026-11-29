# Examples from realpython.com/python-testing/#testing-your-codeA
# SDEV220
# Andrew Seabolt

def test_sum():
    assert sum([1, 2, 3]) == 6, "Should be 6"

if __name__ == "__main__":
    test_sum()
    print("Everything passed")
