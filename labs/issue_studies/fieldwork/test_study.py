"""Regression tests for five independent, offline exercises."""

import unittest

import examples
from examples import dashboard, driver_log, lesson_feedback, octaves, sync_time


class SugarLabs(unittest.TestCase):
    def test_feature(self):
        self.assertEqual(examples.octave_preview(3), [0, 1, 2, 3])

    def test_set_eight(self):
        self.assertEqual(octaves(8), 8)

    def test_lower_bound(self):
        self.assertEqual([octaves(x) for x in (0, -2, 1)], [1, 2, 1])

    def test_reject_invalid_or_excessive(self):
        for n in (False, 1.5, "8", 129):
            with self.subTest(value=n), self.assertRaises(ValueError):
                octaves(n)


class FOSSASIA(unittest.TestCase):
    def test_feature(self):
        pair = examples.time_pair("2026-12-30 02:07:00", "Asia/Kolkata")
        self.assertIn("02:07:00 +0000", pair["utc"])
        self.assertIn("07:37:00 +0530", pair["local"])

    def test_explicit_utc(self):
        self.assertEqual(
            sync_time("2026-12-30 02:07:00", "Asia/Kolkata"),
            "2026-12-30 07:37:00 +0530 [Asia/Kolkata]",
        )

    def test_dst_fold(self):
        zone = "America/New_York"
        self.assertIn("-0400", sync_time("2026-11-01 05:30:00", zone))
        self.assertIn("-0500", sync_time("2026-11-01 06:30:00", zone))

    def test_invalid_timestamp(self):
        with self.assertRaises(ValueError):
            sync_time("2026-02-30 01:00:00", "UTC")


class OWASP(unittest.TestCase):
    def test_feature(self):
        self.assertEqual(examples.dashboard_notice("denied"), "Access denied")

    def test_denied_not_missing(self):
        self.assertEqual(dashboard("denied")["view"], "access-denied")

    def test_unknown_fails_closed(self):
        self.assertEqual(dashboard("unexpected")["view"], "access-denied")
        self.assertEqual(dashboard("missing")["view"], "not-found")

    def test_safe_return(self):
        self.assertEqual(dashboard("denied")["return_to"], "/projects")
        self.assertIsNone(dashboard("allowed")["return_to"])


class OpenWISP(unittest.TestCase):
    def test_feature(self):
        self.assertEqual(examples.log_preview({}), {"enabled": False, "file": None})
        self.assertTrue(examples.log_preview({"CHROMEDRIVER_LOG": "true"})["enabled"])

    def test_zero_not_truthy(self):
        self.assertIsNone(driver_log({"CHROMEDRIVER_LOG": "0"}))

    def test_enabled_and_default(self):
        self.assertEqual(driver_log({"CHROMEDRIVER_LOG": "1"}), "chromedriver.log")
        self.assertIsNone(driver_log({}))

    def test_opt_in_not_path(self):
        self.assertEqual(driver_log({"CHROMEDRIVER_LOG": " yes "}), "chromedriver.log")
        with self.assertRaises(ValueError):
            driver_log({"CHROMEDRIVER_LOG": "../out.log"})


class LearningEquality(unittest.TestCase):
    def test_feature(self):
        error = {"id": "BLANK", "metadata": {"field": "title"}}
        self.assertEqual(
            examples.lesson_notice([error]),
            {"focus": "title", "message": "Enter a lesson title."},
        )

    def test_blank_title(self):
        error = {"id": "BLANK", "metadata": {"field": "title"}}
        self.assertEqual(lesson_feedback([error]), ("title", "required"))

    def test_unique_and_wrong_field(self):
        error = {"id": "UNIQUE", "metadata": {"field": "title"}}
        self.assertEqual(lesson_feedback([error]), ("title", "duplicate"))
        error["metadata"]["field"] = "description"
        self.assertEqual(lesson_feedback([error]), (None, "save-error"))

    def test_malformed_and_multiple(self):
        self.assertEqual(
            lesson_feedback([None, {"metadata": None}]), (None, "save-error")
        )
        error = {"id": "BLANK", "metadata": {"field": "title"}}
        self.assertEqual(lesson_feedback([None, error]), ("title", "required"))


if __name__ == "__main__":
    unittest.main()
