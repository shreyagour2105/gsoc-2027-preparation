import unittest


class TestStudy(unittest.TestCase):
    def test_insets(self):
        from layout import content_bounds

        self.assertEqual(content_bounds(360, 800, [6, 24, 6, 32]), [6, 24, 354, 768])

    def test_insets_exceed_display(self):
        from layout import content_bounds

        with self.assertRaises(ValueError):
            content_bounds(360, 800, [180, 20, 180, 20])


if __name__ == "__main__":
    unittest.main()
