# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Portable bundle inventory shared by the installer and environment check."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "mythic", "mythicmobs", "mythiccrucible", "mythic-interactables",
    "mythic-modelengine", "mythic-effects", "mythic-tooltips",
    "mythic-integrations", "mythic-validation",
)


def verify(directory):
    errors = []
    for name in SKILLS:
        entry = directory / name / "SKILL.md"
        if not entry.is_file():
            errors.append(f"Missing {entry}")
        elif f"name: {name}" not in entry.read_text(encoding="utf-8").splitlines():
            errors.append(f"Invalid name in {entry}")
    return errors
