import os, unittest
class Retry(unittest.TestCase):
    def test_second_attempt(self):
        self.assertNotEqual(os.environ.get("GITHUB_RUN_ATTEMPT"), "1", "fails on the first attempt only")
