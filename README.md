<h1 align="center">Mythic Skills for Codex</h1>

<p align="center">Build and troubleshoot Minecraft server packs with Codex.</p>

<p align="center">
  <a href="https://github.com/midday34/mythic-skills/actions/workflows/validate.yml"><img alt="Validation status" src="https://github.com/midday34/mythic-skills/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <a href="#skills"><img alt="9 Codex skills" src="https://img.shields.io/badge/Codex-9%20skills-7950b8?style=flat-square"></a>
  <a href="INSTALL.md"><img alt="Installer requires Python 3.10 or later" src="https://img.shields.io/badge/installer-Python%203.10%2B-425466?style=flat-square"></a>
  <a href="#licensing"><img alt="Content under CC BY-SA 4.0" src="https://img.shields.io/badge/content-CC%20BY--SA%204.0-27765b?style=flat-square"></a>
  <a href="#licensing"><img alt="Code under GPL version 3 only" src="https://img.shields.io/badge/code-GPL--3.0--only-27765b?style=flat-square"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#skills">Skills</a> ·
  <a href="INSTALL.md">Installation guide</a> ·
  <a href="https://github.com/midday34/mythic-skills/blob/main/CONTRIBUTING.md">Contributing</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

Start with `$mythic` to trace an interaction across MythicMobs, MythicCrucible, ModelEngine and related plugins. The skills work on your pack files. You can review dependencies, diagnose a failed trigger or prepare a staged update without connecting to a running server.

## Quick start

Download and extract the repository or release archive. Open a terminal in the folder containing this README. With Python 3.10 or later, run the following commands, replacing the sample path with your existing project folder.

```sh
python -B scripts/install.py --project "/path/to/project" --dry-run
python -B scripts/install.py --project "/path/to/project"
```

The installer copies the skills into `<project>/.agents/skills/` and stops if a skill with the same name already exists. See the [installation guide](INSTALL.md) for Windows PowerShell, macOS, Linux, manual installation without Python and upgrades.

Start a **new Codex session** in that project. Try a read-only request first.

```text
$mythic Trace the right-click interaction in my pack. For each skill,
identify the caster, trigger and target. Flag any missing references
and list what I should verify in game. Leave the files unchanged.
```

## Skills

| Skill | When to use it |
| --- | --- |
| [`$mythic`](skills/mythic/SKILL.md) | Map plugin dependencies, choose a workflow and plan a staged change. |
| [`$mythicmobs`](skills/mythicmobs/SKILL.md) | Trace metaskills, conditions, target selection and variable lifetimes. |
| [`$mythiccrucible`](skills/mythiccrucible/SKILL.md) | Configure custom items, use triggers, model components, persistent data and lore. |
| [`$mythic-interactables`](skills/mythic-interactables/SKILL.md) | Handle placement, ownership, removal and recovery after a restart. |
| [`$mythic-modelengine`](skills/mythic-modelengine/SKILL.md) | Bind blueprints to entities and synchronize animation cues with server actions. |
| [`$mythic-effects`](skills/mythic-effects/SKILL.md) | Time sounds and particles, select viewers and estimate proximity scan costs. |
| [`$mythic-tooltips`](skills/mythic-tooltips/SKILL.md) | Debug conditional HUD presets, dynamic text, frame alignment and title conflicts. |
| [`$mythic-integrations`](skills/mythic-integrations/SKILL.md) | Check WorldGuard and Towny access, Skript bridges, permissions and command providers. |
| [`$mythic-validation`](skills/mythic-validation/SKILL.md) | Audit a staged pack and plan server acceptance tests. |

## Audit a pack offline

The optional [read-only validator](skills/mythic-validation/SKILL.md) uses PyYAML. From the repository root, use a [virtual environment](INSTALL.md#optional-offline-tools) and point the validator at a copy of your plugins folder or a pack containing `Items`, `Mobs` or `Skills` directories.

```sh
python -m pip install -r requirements.txt
python -B skills/mythic-validation/scripts/audit.py "/path/to/staged/plugins"
```

Include shared packs and blueprints in the scanned folder to resolve cross-pack IDs and animation names.

| Option | What it checks |
| --- | --- |
| `--require PATH` | A required file exists relative to the scanned folder. |
| `--forbid TEXT` | A literal marker such as a temporary debug label is absent from YAML and Skript files. |
| `--cycle SKILL` | A single unit-speed state in a straight-line skill has the expected total delay at 20 ticks per second. |
| `--strict` | Warnings also produce a nonzero exit code. |

**What still needs a server?** The audit can flag duplicate keys, unresolved literal references and missing clips. Verify dynamic placeholders, permissions, event delivery and persistence on the target plugin versions. The package includes no server or plugin binaries.

## Related project

See [Blockbench Skills](https://github.com/midday34/blockbench-skills) for authoring models, textures and animations. Each collection installs independently.

## Licensing

[Original project](https://github.com/midday34/mythic-skills) by [midday34](https://github.com/midday34).

- Skill text, documentation, templates and metadata use [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt).
- Python and JavaScript source files use [GPL-3.0-only](LICENSES/GPL-3.0-only.txt).

Commercial use and resale are allowed under the applicable terms. Independent work created with the tools can be sold without crediting this project. See [license scope](LICENSE) and [suggested attribution](NOTICE).
