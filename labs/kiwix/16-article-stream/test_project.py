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

    def test_skip_unsupported_schemes(self):
        html = '<video src="file:///tmp/x"><source src="data:text/plain,x"><source src="ok.mp4"></video>'
        self.assertEqual(
            run({"articles": [{"url": "https://example.org/", "html": html}]})[0][
                "media"
            ],
            ["https://example.org/ok.mp4"],
        )

    def test_duplicates_and_poster(self):
        html = '<video poster="still.png"><source src="clip.mp4"><source src="./clip.mp4"></video>'
        self.assertEqual(
            run({"articles": [{"url": "https://example.org/", "html": html}]})[0][
                "media"
            ],
            ["https://example.org/clip.mp4"],
        )


if __name__ == "__main__":
    unittest.main()
