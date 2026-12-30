import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_translation(self):
        self.assertEqual(run(EXAMPLE)["title"]["rendered"], "Hola")

    def test_missing_token(self):
        result = run(
            dict(EXAMPLE, translations={"details": ["Date: {SEXPR_0}", "Fecha"]})
        )
        self.assertFalse(result["details"]["translated"])


if __name__ == "__main__":
    unittest.main()
