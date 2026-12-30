import unittest

from dashboard import FIELDS, form, validate
from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_documented_filters(self):
        markup = form({"organization_slug": 'a"b'})
        for key in FIELDS:
            self.assertIn(f'name="{key}"', markup)
        self.assertIn("a&quot;b", markup)

    def test_conflicting_filters(self):
        with self.assertRaises(ValueError):
            validate({"time": "3d", "start": "2026-01-01 00:00:00"})

    def test_parity(self):
        for backend in ("influx1", "influx2", "elastic"):
            self.assertEqual(run(dict(EXAMPLE, backend=backend))["mean"], 25)

    def test_empty(self):
        self.assertIsNone(run(dict(EXAMPLE, device="missing"))["mean"])

    def test_deferred_adapters(self):
        fixtures = {
            "influx1": {"values": [[2, 20]]},
            "influx2": [{"_time": 2, "_value": 20}],
            "elastic": {"hits": {"hits": [{"_source": {"timestamp": 2, "value": 20}}]}},
        }
        for name, response in fixtures.items():
            self.assertEqual(
                run(dict(EXAMPLE, backend=name, response=response))["samples"],
                [(2, 20)],
            )

    def test_range_and_identifier(self):
        for bad in ({"to": 2}, {"device": "other' OR 1=1"}, {"backend": "unknown"}):
            with self.assertRaises(ValueError):
                run(dict(EXAMPLE, **bad))

    def test_response_order(self):
        records = [{"_time": 3, "_value": 30}, {"_time": 2, "_value": 20}]
        self.assertEqual(
            run(dict(EXAMPLE, response=records))["samples"], [(2, 20), (3, 30)]
        )

    def test_response_duplicates(self):
        records = [{"_time": 3, "_value": 30}, {"_time": 3, "_value": 10}]
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, response=records))


if __name__ == "__main__":
    unittest.main()
