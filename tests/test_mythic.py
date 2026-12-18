# SPDX-License-Identifier: GPL-3.0-only
"""CLI regressions for the staged pack audit. All inputs are synthetic."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

AUDIT = Path(__file__).resolve().parents[1] / "skills/mythic-validation/scripts/audit.py"


class CycleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "Skills").mkdir()
        (self.root / "box.bbmodel").write_text('{"animations":[{"name":"open","length":1}]}')
        self.source = self.root / "Skills/action.yml"

    def check_cycle(self, *steps, expected=0, flags=(), extra="", state="mid=box;s=open"):
        body = "Open:\n  Skills:\n  - delay 7\n  - state{" + state + "} @self\n"
        body += "".join(f"  - {step}\n" for step in steps) + extra
        self.source.write_text(body)
        run = subprocess.run([sys.executable, "-B", AUDIT, self.root, "--cycle", "Open", "--strict", *flags],
                             capture_output=True, text=True)
        output = run.stdout + run.stderr
        self.assertNotIn("Traceback", output)
        self.assertEqual(run.returncode, expected, output)
        self.assertEqual(self.source.read_text(), body)
        return output

    def test_literal_forms(self):
        for step in ["delay 20", "delay{ticks=20}", "DELAY{ Ticks = 20 }"]:
            with self.subTest(step=step):
                self.assertIn("20 delay ticks", self.check_cycle(step))

    def test_mixed_sequence_ignores_mechanic_attribute(self):
        self.check_cycle("delay 8", "sound{s=example;delay=15} @self", "delay{ticks=12}")

    def test_hidden_overrun(self):
        report = self.check_cycle("delay 20", "delay{ticks=5}", expected=1)
        self.assertIn("25 delay ticks", report)
        self.assertIn("duration mismatch", report)

    def test_state_aliases_and_removal(self):
        self.check_cycle("delay 20", "state{m=box;state=open;remove=true} @self",
                         state="modelid=box;state=open;speed=1.0")
        self.check_cycle("delay 20", state="m=variant;srcmodelid=box;s=open")

    def test_unsupported_state_timing(self):
        for timing in ["speed=2", "sp=0.5", "delay=4"]:
            with self.subTest(timing=timing):
                out = self.check_cycle("delay 20", state="mid=box;s=open;" + timing, expected=1)
                self.assertIn("unknown duration", out)

    def test_unknown_delays_never_confirm_duration(self):
        for step in ["delay <caster.var.wait>", "delay{ticks=<caster.var.wait>}",
                     "delay{ticks=4} ?onGround", "delay{ticks=-1}", "delay{ticks=}", "delay"]:
            with self.subTest(step=step):
                report = self.check_cycle("delay 20", step, expected=1)
                self.assertIn("expected literal delay", report)
                self.assertNotIn("20 delay ticks", report)

    def test_release_notes_stay_advisory(self):
        (self.root / "backup.yml.bak").touch()
        (self.root / "helper.sk").write_text("# [DEBUG]")
        alias = "Alias:\n  Skills:\n  - skill{s=Open}\n"
        report = self.check_cycle("delay 20", flags=("--review",), extra=alias)
        for marker in ["backup.yml.bak", "[DEBUG]", "Alias forwards to Open"]:
            self.assertIn(marker, report)
        self.assertNotIn("REVIEW", self.check_cycle("delay 20", extra=alias))
        report = self.check_cycle("delay 20", flags=("--review", "--forbid", "[DEBUG]"), expected=1)
        self.assertIn("release marker", report)


if __name__ == "__main__":
    unittest.main()
