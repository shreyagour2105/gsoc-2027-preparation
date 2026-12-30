import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_once(self):
        self.assertEqual(len(run(EXAMPLE)), 1)

    def test_provider_scoped(self):
        self.assertEqual(
            run({"versions": [["doppler", "a", "1"], ["infisical", "a", "2"]]}), []
        )


if __name__ == "__main__":
    unittest.main()
