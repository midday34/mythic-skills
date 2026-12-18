---
name: mythic-validation
description: Audit Mythic YAML packs and ModelEngine bindings, diagnose failing triggers, review staged releases for debug remnants and forwarding skills, and plan server acceptance tests.
---

# Static audit

Run [audit.py](scripts/audit.py) with Python 3.10+ and PyYAML 6 from this skill directory. Point it at a staged plugins tree or a named pack containing Items, Mobs or Skills folders. Include all relevant packs for cross-pack IDs. Use repeated flags as needed.

```sh
python -B scripts/audit.py STAGE --require Skript/scripts/access.sk --forbid "[PROBE]" --cycle ExampleCycle
```

- Checks YAML syntax and duplicate keys, IDs by category, direct Skills lists, braces and double quotes. Scans `.sk` text for `--forbid` literals and optional `--review` markers without parsing Skript. Required file paths are relative to the stage.
- Recognizes a subset of literal skill, sudoskill, callback, summon, giveitem and dropitem references. Review warnings for external IDs and vanilla materials. Variable hints compare simple names across scanned mechanics without proving scope, ordering or persistence.
- Checks model IDs against .bbmodel stems and state names against clips. For state lookup a source model ID takes precedence over the receiving model. Validate the actual receiving entity and attachments separately.
- Use `--cycle` only for a straight-line sequence with one immediate state at unit speed. It sums standalone `delay 12` and `delay{ticks=12}` steps after that state at 20 Hz. A mechanic's own `delay=12` schedules that mechanic independently. A scheduled state, non-unit speed or unmeasurable delay (dynamic, conditional or malformed) fails the requested timing check. For such sequences omit that cycle from the literal audit and verify real cue times, branches, nested skills and recovery in playback.
- Exit 1 indicates errors or warnings with `--strict`. Exit 0 means the selected checks completed without blocking findings. Dynamic expressions, inheritance, condition-only references, custom syntax, tag delivery and plugin loading require separate review. Restrict scans to intended files. Keep reports containing private configuration local.

# Release review

Run `python -B scripts/audit.py STAGE --review` on a handoff. Combine with existing flags as needed. Review notes are advisory even under `--strict`. Use `--forbid` for known blocking markers. The review lists common debug and placeholder text with line numbers, backup or diagnostic paths, and bare single-call forwarding skills. Confirm each finding against the active pack. Public aliases, cross-pack entry points and test fixtures can be intentional.

Trace callers before combining skills. Check ID prefixes, file placement, indentation, useful tuning comments, inherited targets and stage-specific settings. Review long call chains, unused definitions and stale copies with the complete dependency set, including dynamic IDs and callbacks. Keep diagnostics out of delivery. Preserve live command slots and version-sensitive parameters. Report findings without changing the stage during an audit.

# Server evidence

Read startup errors in dependency order. Use distinct temporary markers at trigger, target selection, condition, mutation and receipt. Log the smallest decisive values. Keep diagnostics separate from releases. Compare a clean launch with reload when results alternate.

Check ordinary and privileged players, intended game modes, both hands, protected boundaries, duplicate events, multiple viewers, missing dependencies, reload, chunk unload and cold restart. Include only relevant scenarios. Record expected and observed behavior and recovery on failure.

For delivery list changed paths, dependencies and versions, load order, configuration points, obsolete duplicates, installation checks and rollback including saved data. Stage separately from live files. Confirm that required scripts, assets and presets travel together. Do not equate static success with a verified deployment.
