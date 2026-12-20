import time
import unittest


class SlowTest(unittest.TestCase):
    def test_takes_a_while(self):
        time.sleep(150)
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
