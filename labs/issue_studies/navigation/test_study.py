import unittest


class TestStudy(unittest.TestCase):
    def test_access_denied_destination(self):
        from navigation import destination

        self.assertEqual(
            destination("program-1", False, {"program-1"}), "/programs/program-1"
        )
        self.assertEqual(destination("missing", False, {"program-1"}), "/programs")
        self.assertIsNone(destination("program-1", True, {"program-1"}))

    def test_bad_key(self):
        from navigation import destination

        with self.assertRaises(ValueError):
            destination("../bad", False, set())


if __name__ == "__main__":
    unittest.main()
