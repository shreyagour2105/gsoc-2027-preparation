import unittest

from csp import parse, render


class TestStudy(unittest.TestCase):
    def test_policy(self):
        for header, expected in [
            ("default-src 'self';", {"default-src": ["'self'"]}),
            ("upgrade-insecure-requests", {"upgrade-insecure-requests": []}),
            (
                "; ; sandbox; script-src 'self' ;",
                {"sandbox": [], "script-src": ["'self'"]},
            ),
            (
                "default-src 'self' https://example.org",
                {"default-src": ["'self'", "https://example.org"]},
            ),
        ]:
            with self.subTest(header=header):
                self.assertEqual(parse(header), expected)
                self.assertEqual(parse(render(expected)), expected)

    def test_empty(self):
        self.assertEqual(parse(" ; ; "), {})

    def test_first_occurrence(self):
        self.assertEqual(parse("sandbox; SANDBOX allow-scripts"), {"sandbox": []})

    def test_render(self):
        self.assertEqual(
            render({"sandbox": [], "default-src": ["'self'"]}),
            "sandbox; default-src 'self'",
        )


if __name__ == "__main__":
    unittest.main()
