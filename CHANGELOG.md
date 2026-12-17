# Changelog

All notable changes follow [Keep a Changelog](https://keepachangelog.com/).

## [0.1.0] - 2026-12-17

### Added
- Project scaffold (src layout), reproducible tool setup script.
- Slither plugin skeleton with the `lg-legacy-version` detector.
- Test fixtures for Solidity 0.6.12 (wrapping) and 0.8.20 (checked) arithmetic.
- CI (ruff + pytest on Python 3.10 and 3.12), pre-commit hooks.
- `.gitattributes` / `.editorconfig` enforcing LF line endings.

### Fixed
- CI lint failures (unused imports, deprecated typing aliases).
- Deprecated `project.license` table replaced by an SPDX expression.
