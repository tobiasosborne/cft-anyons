"""Standard-library tests for scripts/pace.py. Run python3 tests/test_pace.py."""
import importlib.util
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "pace", Path(__file__).resolve().parent.parent / "scripts" / "pace.py")
pace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pace)

NOW = datetime(2026, 1, 8, 12, 0, tzinfo=timezone.utc)
WEEK = 10080


def snap(windows, checked="2026-01-08T11:50:00Z"):
    return {"usageLimits": {"checkedAt": checked, "windows": windows}}


class PaceTest(unittest.TestCase):
    def run_dir(self, files):
        with tempfile.TemporaryDirectory() as d:
            for name, data in files.items():
                (Path(d) / f"{name}.json").write_text(json.dumps(data))
            return "\n".join("\n".join(pace.report(p, d, NOW)) for p in pace.PROVIDERS)

    def test_weekly_gap(self):
        w = {"kind": "weekly", "label": "Weekly", "usedPercent": 60.5, "windowDurationMins": WEEK,
             "resetsAt": "2026-01-11T00:00:00Z"}  # 2.5 of 7 days left, 64.3% elapsed
        a = pace.assess(w, NOW, NOW)
        self.assertAlmostEqual(a["elapsed"], 100 * 4.5 / 7)
        self.assertLess(a["gap"], 0)
        self.assertFalse(a["short"])

    def test_short_window_is_a_cap(self):
        w = {"kind": "session", "label": "5h", "usedPercent": 40, "windowDurationMins": 300,
             "resetsAt": "2026-01-08T14:00:00Z"}
        a = pace.assess(w, NOW, NOW)
        self.assertTrue(a["short"])
        self.assertIn("cap headroom about 60", pace.window_lines(a)[0])

    def test_unknowns_are_explicit(self):
        out = self.run_dir({"codex": snap([{"kind": "weekly", "label": "Weekly", "usedPercent": 6}])})
        self.assertIn("elapsed unavailable", out)
        self.assertIn("pace unavailable", out)
        self.assertIn("claudeAgent  checkedAt unavailable", out)
        self.assertIn("no usage windows available", out)
        self.assertIn("short window cap unavailable", out)

    def test_only_gemini_labels(self):
        out = self.run_dir({"antigravity": snap([
            {"kind": "weekly", "label": "Gemini Models", "usedPercent": 10, "windowDurationMins": WEEK},
            {"kind": "weekly", "label": "Claude and GPT models", "usedPercent": 99, "windowDurationMins": WEEK}])})
        self.assertIn("used 10%", out)
        self.assertNotIn("99%", out)

    def test_stale_and_reset_passed(self):
        w = {"kind": "weekly", "label": "Weekly", "usedPercent": 50, "windowDurationMins": WEEK,
             "resetsAt": "2026-01-08T11:00:00Z"}
        out = self.run_dir({"claudeAgent": snap([w], checked="2026-01-08T08:00:00Z")})
        self.assertIn("treat as stale", out)
        self.assertIn("no longer apply", out)

    def test_codex_daily_note_without_burn(self):
        out = self.run_dir({"codex": snap([])})
        self.assertNotIn("about 14.3", out)  # no windows, no daily lines
        out = self.run_dir({"codex": snap([{"kind": "weekly", "label": "Weekly", "usedPercent": 6,
                                             "windowDurationMins": WEEK, "resetsAt": "2026-01-14T00:00:00Z"}])})
        self.assertIn("about 14.3 points", out)
        self.assertIn("about 15.0 points", out)
        self.assertIn("today's burn unavailable", out)

    def test_codex_first_day_counts_since_reset_only(self):
        w = {"kind": "weekly", "label": "Weekly", "usedPercent": 7,
             "windowDurationMins": WEEK, "resetsAt": "2026-01-15T00:00:00Z"}
        self.assertIn("7% of weekly quota used since reset", self.run_dir({"codex": snap([w])}))
        prior = snap([w], checked="2026-01-07T23:59:59Z")
        self.assertNotIn("used since reset", self.run_dir({"codex": prior}))

    def test_muse_windows_are_read_from_the_same_offline_cache(self):
        windows = [
            {"kind": "session", "label": "Session", "usedPercent": 7,
             "windowDurationMins": 300, "resetsAt": "2026-01-08T14:00:00Z"},
            {"kind": "weekly", "label": "Weekly", "usedPercent": 22,
             "windowDurationMins": WEEK, "resetsAt": "2026-01-11T00:00:00Z"},
        ]
        out = self.run_dir({"muse": {**snap(windows), "account": "private text"}})
        self.assertIn("muse  checked 10m ago", out)
        self.assertIn("cap headroom about 93 points", out)
        self.assertIn("Weekly  used 22%", out)
        self.assertIn("under pace", out)
        self.assertNotIn("private text", out)

    def test_codex_interval_cannot_cross_a_reset_or_run_backwards(self):
        w = {"kind": "weekly", "label": "Weekly", "usedPercent": 25,
             "windowDurationMins": WEEK, "resetsAt": "2026-01-11T00:00:00Z"}
        start = pace.parse_time("2026-01-08T07:00:00Z")
        change = pace.codex_change((start, 21), NOW, NOW, [w])
        self.assertIn("(5h 00m) about 4.0 weekly points", change)
        for at, used in ((start, 30), (NOW, 22), (pace.parse_time("2026-01-03T22:00Z"), 3)):
            self.assertIn("unavailable", pace.codex_change((at, used), NOW, NOW, [w]))
        for checked in (None, pace.parse_time("2026-01-08T14:00Z")):
            self.assertIn("unavailable", pace.codex_change((start, 21), checked, NOW, [w]))


if __name__ == "__main__":
    unittest.main()
