# Installation

Choose one method per project. The CLI manages its own lockfile. The bundled Python installer and manual copy work independently. Avoid mixing methods for the same skill names.

## Skills CLI

Run these commands **inside the receiving project** with Node.js 22.20+ and npm. The examples pin [skills](https://github.com/vercel-labs/skills) to the version tested locally. GitHub sources require access to the repository. For a local checkout, replace `midday34/mythic-skills` with the path to the extracted repository root.

```sh
npx skills@1.11.0 add midday34/mythic-skills --list
npx skills@1.11.0 add midday34/mythic-skills --project --agent codex --skill "*" --yes
npx skills@1.11.0 list
```

The quoted wildcard selects every skill for the specified agent. Omit `--yes` for interactive selection in a regular terminal. Back up existing skills before replacing them. The CLI records project installs in `skills-lock.json`. Review the [CLI telemetry settings](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md#telemetry) before using private sources.

| Agent | Value for `--agent` | Project directory |
| --- | --- | --- |
| Codex | `codex` | `.agents/skills/` |
| Claude Code | `claude-code` | `.claude/skills/` |
| Cursor | `cursor` | `.agents/skills/` |
| GitHub Copilot | `github-copilot` | `.agents/skills/` |

The shared directory can affect several agents when a skill is removed. Use `--copy` to avoid symlinks. The CLI installs individual skill directories. Keep a repository checkout or release ZIP for the top-level scripts and optional dependency list. Restart your agent session after installation.

### Selective installation

The CLI does not follow Markdown links to install sibling skills. These skills have no cross-skill file links in this release and can be installed individually:

- `mythic-effects`, `mythic-integrations`, `mythic-modelengine`, `mythic-tooltips`, `mythic-validation`.

The `mythicmobs` skill links to `mythic` and `mythic-validation`. The `mythic` entry point links to all eight specialists. Install all nine skills for complete references. If you only need the offline auditor, install `mythic-validation` alone.

```sh
npx skills@1.11.0 add midday34/mythic-skills --project --agent codex --skill mythic-validation --yes
```

### Update or remove CLI installations

For a Git-backed install, check project updates and update just this source. Use the exact source recorded in `skills-lock.json` if it differs from the shorthand below.

```sh
npx skills@1.11.0 check --project
npx skills@1.11.0 update --project --source midday34/mythic-skills
```

For a local folder source, refresh the folder and repeat the original `add` command. Version 1.11.0 skips local paths during `update`. To remove one skill, run the following command and review the selection.

```sh
npx skills@1.11.0 remove mythic-validation --agent codex
```

## Local setup

Extract the archive before running the commands below. Open a terminal in the folder containing this file.

## Manual installation without Python

Copy the nine directories inside `skills/` into the destination below. Each skill should be one directory below the destination, for example `.agents/skills/mythic/SKILL.md`. Keep the sibling names and internal files intact. The skill map is optional. Preserve unrelated skills.

| Scope | Destination |
|---|---|
| One project | `<project>/.agents/skills/` |
| Windows user | `%USERPROFILE%\.agents\skills\` |
| macOS or Linux user | `~/.agents/skills/` |

## Scripted installation

Use Python 3.10 or later. Replace the sample path with your project root. The installer refuses existing skill names before copying. It leaves Codex settings and unrelated skills alone.

### Windows PowerShell

```powershell
$Project = 'C:\Projects\My Packs'
py -3 -B scripts/check_environment.py
py -3 -B scripts/install.py --project "$Project" --dry-run
py -3 -B scripts/install.py --project "$Project"
py -3 -B scripts/check_environment.py --skills "$Project\.agents\skills"
```

For user scope, use `py -3 -B scripts/install.py --user` instead of the project install. Verify with `--skills "$HOME\.agents\skills"`. If the Python launcher is unavailable, substitute a working Python 3 interpreter.

### macOS and Linux

```sh
project="$HOME/Projects/My Packs"
python3 -B scripts/check_environment.py
python3 -B scripts/install.py --project "$project" --dry-run
python3 -B scripts/install.py --project "$project"
python3 -B scripts/check_environment.py --skills "$project/.agents/skills"
```

For user scope, use `python3 -B scripts/install.py --user` instead. Verify with `--skills "$HOME/.agents/skills"`.

## Confirm discovery

Start a fresh Codex session in the installed project. Check the skills list or type `$mythic`. Try `$mythic List the available Mythic workflows without editing files.` If missing, confirm the directory depth and that the project is trusted and visible to the Codex environment. Check for duplicate skill names in both scopes. See [Codex skills](https://developers.openai.com/codex/skills/).

## Optional offline tools

Create the virtual environment in a persistent location. Here it lives alongside this guide. Use the same interpreter for validation. Tell Codex its absolute path if needed.

Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -B scripts/check_environment.py --require-validator
```

macOS and Linux

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B scripts/check_environment.py --require-validator
```

The check verifies installed resources and optional PyYAML support. See [limits and examples](skills/mythic-validation/SKILL.md).

## Upgrade and removal for manual and Python installs

Check [VERSION](VERSION) and [CHANGELOG.md](CHANGELOG.md). Back up your installed folders outside the discovery directories. Review any local customizations, move the nine previous folders aside and install the new set. To uninstall, remove only the nine folders you installed. The optional Python environment has its own lifecycle.
