import unittest

from project import run


class TestLab(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(
            [x["accepted"] for x in run({"values": [-(2**63), 2**63 - 1, 2**63]})],
            [True, True, False],
        )

    def test_bool(self):
        self.assertFalse(run({"values": [True]})[0]["accepted"])


if __name__ == "__main__":
    unittest.main()
