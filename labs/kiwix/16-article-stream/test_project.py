import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_nested(self):
        self.assertEqual(run(EXAMPLE)[0]["media"], ["https://example.org/a/clip.mp4"])

    def test_no_media(self):
        self.assertEqual(
            run(
                {
                    "articles": [
                        {"url": "https://example.org", "html": "<video></video>"}
                    ]
                }
            )[0]["media"],
            [],
        )


if __name__ == "__main__":
    unittest.main()
