# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Check a small generated pack, then introduce one fault at a time."""
def test_tools(skills, work, run):
    stage = work / "stage"
    folder = stage / "Skills"
    folder.mkdir(parents=True)
    path = folder / "test.yml"
    body = """Open:
  Skills:
  - state{mid=box;s=open} @self
  - delay 20
  - skill{s=Finish} @self
Finish:
  Skills: []
"""
    path.write_text(body)
    (stage / "box.bbmodel").write_text('{"animations":[{"name":"open","length":1}]}')
    audit = (skills / "mythic-validation/scripts/audit.py", stage, "--cycle", "Open", "--strict")
    run(*audit)
    for old, new, diagnostic in (
        ("delay 20", "delay 19", "duration mismatch"),
        ("s=open", "s=closed", "missing clip"),
        ("s=Finish", "s=Unknown", "unresolved Skills"),
        ("s=Finish}", "s=Finish", "unbalanced"),
        ("Finish:", "Finish: {}\nFinish:", "duplicate key"),
    ):
        path.write_text(body.replace(old, new))
        if diagnostic not in run(*audit, expected=1):
            raise ValueError(f"Missing diagnostic: {diagnostic}")
    path.write_text(body)
    if "Required file missing" not in run(*audit, "--require", "access.sk", expected=1):
        raise ValueError("Missed missing script")
    (stage / "access.sk").write_text("# [PROBE]")
    if "release marker" not in run(*audit, "--forbid", "[PROBE]", expected=1):
        raise ValueError("Missed release marker")
