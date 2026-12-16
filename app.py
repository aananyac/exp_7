
import unittest

def calculate(a, b):
    return a + b

class TestAddition(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(10, 5), 15)

if __name__ == "__main__":
    print("Addition:", calculate(10, 5))
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
