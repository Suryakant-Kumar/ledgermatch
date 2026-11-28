import unittest
import workflows

class NetRegressionTests(unittest.TestCase):
    def test_regression_net_00(self):
        self.assertEqual(workflows.net([("a", 100), ("a", 100)]), 100)
    def test_regression_net_01(self):
        self.assertEqual(workflows.net([("a",101),("b",-1),("b",-1)]),100)
    def test_regression_state_00(self):
        self.assertEqual(workflows.state([*[1000001, 100001]]),"partial")
    def test_regression_state_00(self):
        self.assertEqual(workflows.state([*[108, -6]]),"invalid")

if __name__ == "__main__":
    unittest.main()