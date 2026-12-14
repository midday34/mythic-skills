# Installation

Extract the archive before running commands. Open a terminal in the folder containing this file. Pick one scope. Project installation uses an existing project root and is a good first test.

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

## Upgrade and removal

Check [VERSION](VERSION) and [CHANGELOG.md](CHANGELOG.md). Back up your installed folders outside the discovery directories. Review any local customizations, move the nine previous folders aside and install the new set. To uninstall, remove only the nine folders you installed. The optional Python environment has its own lifecycle.
