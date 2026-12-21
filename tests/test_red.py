import unittest
class Red(unittest.TestCase):
    def test_fails(self):
        self.fail("synthetic failure")
