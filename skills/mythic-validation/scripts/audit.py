# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Read-only checks on a staged plugins tree or a named Mythic pack."""
import argparse
import json
import math
import re
from collections import defaultdict
from pathlib import Path

import yaml


class Unique(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        seen = set()
        for key, _ in node.value:
            if key.tag.endswith(":merge"):
                continue
            name = self.construct_object(key)
            if name in seen:
                raise ValueError(f"duplicate key {name} at line {key.start_mark.line+1}")
            seen.add(name)
        return super().construct_mapping(node, deep)


REFS = {
    "Skills": r"\b(?:sudo)?skill\{(?:[^{}]*?;)?(?:s|skill)=([\w.:-]+)(?=[;}])|\b(?:onTick|onDrop|onStart|onEnd|onHit)=([\w.:-]+)(?=[;}])",
    "Mobs": r"\bsummon\{(?:[^{}]*?;)?(?:type|t|mob)=([\w.:-]+)(?=[;}])",
    "Items": r"\b(?:giveitem|dropitem)\{(?:[^{}]*?;)?(?:i|item)=([\w.:-]+)(?=[;}])",
}
MODEL = re.compile(r"\b(model|state)\{([^{}]*)\}", re.I)
VAR = re.compile(r"(?:<(?:caster|target|trigger|skill)\.var\.|\bvar=(?:caster|target|trigger|skill)\.)([\w-]+)", re.I)
DRAFT = re.compile(r"\[(?:DEBUG|PROBE|TEST)\]|\b(?:TODO|FIXME|REPLACE_ME|CHANGE_ME)\b|replace with your\b", re.I)
SUSPECT_PATH = re.compile(r"(?:^|[./_-])(?:backup|bak|old|tmp|debug|diagnostics?|probe|draft)(?=$|[./_-])|~$", re.I)
FORWARD = re.compile(r"skill\{(?:s|skill)=([\w.:-]+)\}", re.I)
DELAY = re.compile(r"delay(?:\s+([0-9]+)|\s*\{\s*ticks\s*=\s*([0-9]+)\s*\})", re.I)


def balanced(line):
    quote = escape = False
    depth = 0
    for char in line:
        if escape:
            escape = False
        elif char == "\\":
            escape = True
        elif char == '"':
            quote = not quote
        elif not quote:
            depth += (char == "{") - (char == "}")
            if depth < 0:
                return False
    return depth == 0 and not quote


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--require", action="append", default=[], metavar="FILE")
    parser.add_argument("--forbid", action="append", default=[], metavar="TEXT")
    parser.add_argument("--cycle", action="append", default=[], metavar="SKILL")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--review", action="store_true", help="Include advisory release checks")
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error("Expected a directory")
    errors, warnings = [], []
    ids = {k: {} for k in REFS}
    models, sequences = {}, {}
    counts = defaultdict(int)
    variables, written = set(), set()
    for name in args.require:
        path = (root/name).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            errors.append(f"Required file missing or outside root: {name}")
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if args.review and SUSPECT_PATH.search(rel.as_posix()):
            print(f"REVIEW {rel}: check whether this file belongs in the release")
        if path.suffix.lower() not in (".yml", ".yaml", ".sk", ".bbmodel"):
            continue
        try:
            text = path.read_text(encoding="utf-8-sig")
            if path.suffix.lower() == ".bbmodel":
                if path.stem in models:
                    errors.append(f"{rel}: duplicate model stem")
                clips = {}
                for clip in json.loads(text)["animations"]:
                    if clip["name"] in clips:
                        errors.append(f"{rel}: duplicate clip {clip['name']}")
                    ticks = float(clip["length"]) * 20
                    if not math.isfinite(ticks) or ticks < 0:
                        raise ValueError(f"invalid duration for {clip['name']}")
                    clips[clip["name"]] = ticks
                models[path.stem] = clips
                continue
            for marker in args.forbid:
                if marker in text:
                    errors.append(f"{rel}: release marker {marker!r}")
            if args.review:
                for number, line in enumerate(text.splitlines(), 1):
                    if match := DRAFT.search(line):
                        print(f"REVIEW {rel}:{number}: possible draft marker {match[0]!r}")
            if path.suffix.lower() == ".sk":
                continue
            counts["YAML"] += 1
            doc = yaml.load(text, Loader=Unique)
            kind = next((p.title() for p in reversed(rel.parts[:-1]) if p.title() in ids), None)
            if not kind or doc is None:
                continue
            if not isinstance(doc, dict):
                raise ValueError("Expected a mapping")
            for name, spec in doc.items():
                if name in ids[kind]:
                    errors.append(f"{rel}: duplicate {kind} ID {name} in {ids[kind][name]}")
                ids[kind][name] = rel
                if not isinstance(spec, dict):
                    warnings.append(f"{rel}: skipped non-mapping definition {name}")
                    continue
                lines = spec.get("Skills", [])
                if not isinstance(lines, list) or not all(isinstance(s, str) for s in lines):
                    errors.append(f"{rel}: {name} expected a list of skill strings")
                    continue
                sequences[kind, name] = lines
                if args.review and kind == "Skills" and len(spec) == len(lines) == 1:
                    if call := FORWARD.fullmatch(lines[0].strip()):
                        print(f"REVIEW {rel}: {name} forwards to {call[1]}, check callers and public aliases")
        except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as exc:
            errors.append(f"{rel}: {exc}")
    if not any(ids.values()):
        errors.append("No definitions under Items, Mobs or Skills")
    for wanted in args.cycle:
        if ("Skills", wanted) not in sequences:
            errors.append(f"Unknown cycle {wanted}")
    for (kind, name), lines in sequences.items():
        cycle = kind == "Skills" and name in args.cycle
        duration, elapsed = None, 0
        for index, line in enumerate(lines, 1):
            where = f"{ids[kind][name]} {name} step {index}"
            if not balanced(line):
                errors.append(f"{where}: unbalanced braces or double quotes")
            variables.update(VAR.findall(line))
            if line.lower().startswith("setvariable{"):
                written.update(re.findall(r"\bvar=\w+\.([\w-]+)", line, re.I))
            for group, pattern in REFS.items():
                for match in re.finditer(pattern, line, re.I):
                    key = next(x for x in match.groups() if x)
                    counts["references"] += 1
                    if key not in ids[group]:
                        warnings.append(f"{where}: unresolved {group} ID {key}")
            for op, body in MODEL.findall(line):
                params = {k.strip().lower(): v.strip() for k,v in
                          (s.split("=", 1) for s in body.split(";") if "=" in s)}
                mid, state = params.get("mid"), params.get("s")
                if op.lower() == "state":
                    mid = next((params[k] for k in ("srcmodelid", "src", "sid", "srcmodel",
                                                   "modelid", "mid", "m", "model") if k in params), None)
                    state = params.get("state", state)
                if not mid or mid not in models:
                    warnings.append(f"{where}: unresolved model {mid}")
                elif op.lower() == "state":
                    if state not in models[mid]:
                        errors.append(f"{where}: missing clip {mid}/{state}")
                    elif cycle and params.get("remove", params.get("r", "false")).lower() != "true":
                        speeds = [params[k] for k in ("speed", "sp") if k in params]
                        if duration is not None or any(not re.fullmatch(r"1(?:\.0+)?", s) for s in speeds):
                            errors.append(f"{where}: expected one unit-speed state")
                            elapsed = None
                        if params.get("delay", "0") != "0":
                            errors.append(f"{where}: cannot verify a scheduled state")
                            elapsed = None
                        duration = models[mid][state]
            if cycle and duration is not None and re.match(r"\s*delay\b", line, re.I):
                delay = DELAY.fullmatch(line.strip())
                if not delay:
                    errors.append(f"{where}: expected literal delay N or delay{{ticks=N}}, cannot verify cycle")
                    elapsed = None
                elif elapsed is not None:
                    elapsed += int(delay[1] or delay[2])
        if cycle:
            if elapsed is None:
                print(f"Cycle {name}: unknown duration, {duration} clip ticks")
                continue
            print(f"Cycle {name}: {elapsed} delay ticks, {duration} clip ticks")
            if duration is None or abs(duration-elapsed) > .001:
                errors.append(f"{name}: duration mismatch or missing state")
    for key in sorted(variables-written):
        warnings.append(f"Check variable source or external writer: {key}")
    print(dict(counts), {k: len(v) for k,v in ids.items()}, "models", len(models))
    for label, issues in (("WARN", warnings), ("ERROR", errors)):
        for message in sorted(set(issues)):
            print(label, message)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return int(bool(errors or (args.strict and warnings)))


if __name__ == "__main__":
    raise SystemExit(main())
