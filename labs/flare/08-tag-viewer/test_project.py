import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_hidden(self):
        self.assertEqual(
            run(EXAMPLE), [{"text": "welcome", "highlighted": True, "muted": False}]
        )

    def test_precedence(self):
        self.assertEqual(run(dict(EXAMPLE, hidden=["internal", "ui"])), [])


if __name__ == "__main__":
    unittest.main()
