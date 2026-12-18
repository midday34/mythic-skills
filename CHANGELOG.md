# Changelog

## 1.1.0

- Added `--review` to flag potential debug markers, backup files and forwarding skills without failing strict checks on advisory findings.
- Fixed cycle timing for mixed `delay N` and `delay{ticks=N}` steps. Dynamic delays, scheduled starts and unsupported playback speeds now prevent a false timing confirmation.
- Expanded ModelEngine state alias handling and guidance on target inheritance, variant transitions and cleanup.
- Added seven regression tests that run on a clean installation.

## 1.0.1

Added CC BY-SA 4.0 for content and GPL-3.0-only for code. Individual skills retain attribution and bundled scripts include a copy of the GPL.

## 1.0.0

Nine workflows in a linked distribution. Includes a static YAML and blueprint audit, test templates and installation checks.
