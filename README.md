# LegacyGuard

Version-aware Solidity analyzer that **proves** arithmetic risks (integer overflow/underflow)
in legacy (<0.8) contracts and maps privilege/centralization risk.

> Status: early development (Phase 1 — foundation).

## Why
See `docs/` (will be expanded). Short version: existing tools either do not detect overflow
(Slither) or report many unproven findings. LegacyGuard aims to attach *evidence* to every finding.

## License
AGPL-3.0 (see `LICENSE`).

## Installation (development)

    uv python install 3.12
    uv venv --seed --python 3.12 ~/.venvs/legacyguard
    source ~/.venvs/legacyguard/bin/activate
    pip install -e ".[dev]"
    ./scripts/setup_tools.sh
    slither --list-detectors | grep lg-

See `docs/setup-wsl-arch.md` for the WSL2 / Arch notes.
