---
name: mythic-validation
description: Audit Mythic YAML packs and ModelEngine bindings, diagnose failing triggers, verify staged files and plan server acceptance tests.
---

# Static audit

Run [audit.py](scripts/audit.py) with Python 3.10+ and PyYAML 6 from this skill directory. Point it at a staged plugins tree or a named pack containing Items, Mobs or Skills folders. Include all relevant packs for cross-pack IDs. Use repeated flags as needed.

```sh
python -B scripts/audit.py STAGE --require Skript/scripts/access.sk --forbid "[PROBE]" --cycle ExampleCycle
```

- Checks YAML syntax and duplicate keys, IDs by category, direct Skills lists, braces and double quotes. Reads .sk files only for literal forbidden markers. Required file paths are relative to the stage.
- Recognizes a subset of literal skill, sudoskill, callback, summon, giveitem and dropitem references. Review warnings for external IDs and vanilla materials. Variable hints compare simple names across scanned mechanics without proving scope, ordering or persistence.
- Matches model and state mid values against .bbmodel stems and s against clip names. For an explicitly named straight-line cycle compare the sum of literal delays after one unit-speed state to its clip length at 20 Hz. Check the actual pulse, branch conditions, queued states and nested delays separately.
- Exit 1 indicates errors or warnings with `--strict`. Exit 0 means the selected checks completed without blocking findings. Dynamic expressions, inheritance, condition-only references, custom syntax, tag delivery and plugin loading require separate review. Restrict scans to intended files. Keep reports containing private configuration local.

# Server evidence

Read startup errors in dependency order. Use distinct temporary markers at trigger, target selection, condition, mutation and receipt. Log the smallest decisive values. Keep diagnostics separate from releases. Compare a clean launch with reload when results alternate.

Check ordinary and privileged players, intended game modes, both hands, protected boundaries, duplicate events, multiple viewers, missing dependencies, reload, chunk unload and cold restart. Include only relevant scenarios. Record expected and observed behavior and recovery on failure.

For delivery list changed paths, dependencies and versions, load order, configuration points, obsolete duplicates, installation checks and rollback including saved data. Stage separately from live files. Confirm that required scripts, assets and presets travel together. Do not equate static success with a verified deployment.
